"""Web arayüzü: Türkçe makale özetinden anahtar kelime çıkarma ve terim işaretleme.

    cd src
    python app.py            # http://localhost:8000 adresini açar
    python app.py --port 8080 --no-browser --no-embeddings
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
import threading
import traceback
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from anahtar import KeywordExtractor, keyword_key
from bio_alan import load_bio, model_for
from evaluate import TYPES, bio_to_spans
from postprocess import doc_consistency
from tr_corpus import ROOT, TR
from tr_silver import KeywordTyper, load_seed
from tr_text import normalize, split_sentences, tokenize

WEB = ROOT / "web"
MODEL_NAMES = {"hybrid": "Hibrit (CRF + sözlük)", "crf": "CRF", "gazetteer": "Terim sözlüğü"}
MODELS: dict = {}
EXTRACTOR: KeywordExtractor | None = None
EXAMPLES: list[dict] = []
EMB_STATE = "off"        # ek öneri modeli: off | loading | ready | failed


def load_models(use_embeddings: bool) -> None:
    global EXTRACTOR
    MODELS.update(load_bio(ROOT / "models"))
    if (ROOT / "models" / "anahtar_siralayici.pkl").exists():
        print("Anahtar kelime modeli yükleniyor...")
        EXTRACTOR = KeywordExtractor(ROOT / "models", typer=KeywordTyper(load_seed()), use_embeddings=False)
    if not MODELS and EXTRACTOR is None:
        sys.exit("Model bulunamadı. Önce `python run_experiments.py` ve `python run_keywords.py` çalıştırın.")
    if use_embeddings and EXTRACTOR is not None:
        # büyük model arayüzü bekletmesin: ana liste hemen kullanılabilir, ek öneriler model yüklenince gelir
        global EMB_STATE
        EMB_STATE = "loading"
        threading.Thread(target=_load_embeddings, daemon=True).start()


def _load_embeddings() -> None:
    global EMB_STATE
    print("Ek öneri modeli arka planda hazırlanıyor (ilk açılışta yaklaşık 1 GB indirilir)...", flush=True)
    EMB_STATE = "ready" if EXTRACTOR.load_embeddings() else "failed"
    if EMB_STATE == "ready":
        print("Ek öneriler hazır.", flush=True)


def load_examples() -> None:
    """Örnek makaleler (yazar anahtar kelimeleriyle) + altın özetler (elle etiketlenmiş terimlerle)."""
    try:
        from tr_gold import label_sentence
        gold_docs = json.loads((TR / "altin_metinler.json").read_text(encoding="utf-8"))
        ann = json.loads((TR / "altin_etiketler.json").read_text(encoding="utf-8"))
        others = json.loads((TR / "ornek_makaleler.json").read_text(encoding="utf-8"))
    except Exception as exc:
        print("Örnekler yüklenemedi:", exc)
        return
    for d in gold_docs:
        terms = sorted((([t for t, _, _ in tokenize(s)]), typ) for s, typ in ann.get(d["id"], []))
        terms.sort(key=lambda x: -len(x[0]))
        gold = []
        for off, sent in split_sentences(d["text"]):
            toks = tokenize(sent)
            tags, _ = label_sentence([t for t, _, _ in toks], terms)
            for _, b, e, typ in bio_to_spans(tags):
                gold.append({"start": off + toks[b][1], "end": off + toks[e - 1][2], "type": typ})
        EXAMPLES.append({**d, "gold": gold})
    EXAMPLES.extend({**d, "gold": None} for d in others)


def tag_text(model, text: str) -> list[dict]:
    model = model_for(model, text)      # fen metni / diğer alan metni
    sents = [(off, tokenize(s)) for off, s in split_sentences(text)]
    sents = [(off, toks) for off, toks in sents if toks]
    words = [[t for t, _, _ in toks] for _, toks in sents]
    all_tags = doc_consistency(words, [model.tag(w) for w in words])  # belge içi tutarlılık
    spans = []
    for (off, toks), tags in zip(sents, all_tags):
        for _, b, e, typ in bio_to_spans(tags):
            s, en = off + toks[b][1], off + toks[e - 1][2]
            spans.append({"start": s, "end": en, "type": typ, "text": text[s:en]})
    return spans


def is_science(text: str) -> bool:
    """Süreç/Görev/Malzeme türleri fen metinleri için tanımlı; başka alanlarda tür gösterilmez."""
    m = next(iter(MODELS.values()), None)
    return m.is_science(text) if hasattr(m, "is_science") else True


def score(gold: list[dict], pred: list[dict]) -> dict:
    g = {(x["start"], x["end"]) for x in gold}
    gt = {(x["start"], x["end"], x["type"]) for x in gold}
    p = {(x["start"], x["end"]) for x in pred}
    pt = {(x["start"], x["end"], x["type"]) for x in pred}

    def f1(tp, np_, ng):
        pr, rc = (tp / np_ if np_ else 0.0), (tp / ng if ng else 0.0)
        return round(2 * pr * rc / (pr + rc), 3) if pr + rc else 0.0

    return {"boundary_F1": f1(len(g & p), len(p), len(g)), "type_F1": f1(len(gt & pt), len(pt), len(gt))}


def compare_keywords(found: dict, author: list[str], text: str, title: str) -> list[dict]:
    """Yazarın her anahtar kelimesi için: metinden seçilenlerde / metin dışı önerilerde kaçıncı sırada,
    metinde (aday olarak) geçiyor mu?"""
    from anahtar import extract_candidates, partial_match
    from govde import occurrences, root_key, rooted_tokens
    present = set(extract_candidates(text, title))
    # aynı kelimenin çekimi ("gıda güvenliği" ↔ "gıda güvenliğinin") iki gövde bulucudan biriyle eşleşirse bulunmuş sayılır
    ranks, ranks_abs = {}, {}
    for d, lst in ((ranks, found["present"]), (ranks_abs, found["absent"])):
        for i, k in enumerate(lst):
            d.setdefault(tuple(k["key"]), i + 1)
            d.setdefault(("≡", root_key(k["keyword"])), i + 1)
    toks = rooted_tokens(title + " . " + text)
    out = []
    for a in author:
        key, rk = keyword_key(a), ("≡", root_key(a))
        row = {"keyword": a, "rank": ranks.get(key) or ranks.get(rk), "absent_rank": ranks_abs.get(key) or ranks_abs.get(rk),
               "in_text": key in present or bool(occurrences(a, toks))}
        if row["rank"] != 1:
            # birebir yoksa ya da ekranda gösterilen ilk 5/10'un dışında kalabilecekse: önerilerden biri kısmen eşleşiyor mu ("Tarım Sektörü" ↔ "tarım sektörü verileri")
            for i, k in enumerate(found["present"]):
                if i + 1 != row["rank"] and partial_match(tuple(k["key"]), key):
                    row["partial_rank"], row["partial_keyword"] = i + 1, k["keyword"]
                    break
        out.append(row)
    return out


class BadRequest(Exception):
    """Kullanıcıya gösterilecek hata mesajı + HTTP durum kodu."""
    def __init__(self, msg: str, code: int = 400):
        super().__init__(msg)
        self.code = code


class Handler(BaseHTTPRequestHandler):
    # HTTP/1.0'da sunucu yanıtı yollar yollamaz bağlantıyı kapatır; bazı Windows bilgisayarlarda yanıt bu sırada kayboluyor
    # (60 PDF'lik denemede yaklaşık %12). 1.1'de bağlantıyı yanıtı alan tarayıcı kapatır.
    protocol_version = "HTTP/1.1"

    def _send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        if self.close_connection:       # istek gövdesi okunmadıysa bağlantı yeniden kullanılamaz
            self.send_header("Connection", "close")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, obj, code: int = 200) -> None:
        self._send(code, json.dumps(obj, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")

    def do_GET(self):  # noqa: N802
        if self.path in ("/", "/index.html"):
            self._send(200, (WEB / "index.html").read_bytes(), "text/html; charset=utf-8")
        elif self.path == "/api/models":
            self._json({"models": [{"key": k, "name": MODEL_NAMES[k]} for k in MODELS], "types": TYPES,
                        "keywords": EXTRACTOR is not None,
                        "absent": EXTRACTOR is not None and EXTRACTOR.absent is not None,
                        "embeddings": EMB_STATE == "ready", "embeddings_state": EMB_STATE})
        elif self.path.startswith("/api/example"):
            pool = [e for e in EXAMPLES if e["gold"]] if "gold=1" in self.path else EXAMPLES
            if not pool:
                return self._json({"error": "Örnek yok"}, 404)
            self._json(random.choice(pool))
        elif self.path == "/api/results":
            out = {}
            for name, fn in [("terms", "results.json"), ("keywords", "anahtar_kelime_sonuclari.json")]:
                p = ROOT / "results" / fn
                if p.exists():
                    out[name] = json.loads(p.read_text(encoding="utf-8"))
            self._json(out if out else {"error": "Sonuç yok"}, 200 if out else 404)
        else:
            self._json({"error": "Bulunamadı"}, 404)

    def _body(self, limit: int) -> bytes:
        """İstek gövdesini okur; başlık bozuksa ya da gövde çok büyükse BadRequest."""
        keep, self.close_connection = self.close_connection, True     # gövde tam okununca geri alınır
        try:
            n = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            raise BadRequest("Geçersiz istek başlığı") from None
        if n < 0:
            raise BadRequest("Geçersiz istek başlığı")
        if n > limit:
            # gövde okunmadan kapatılırsa tarayıcı hata mesajını göremez; makul bir sınıra kadar okuyup atılır
            left = min(n, 200 << 20)
            while left > 0 and (chunk := self.rfile.read(min(left, 1 << 20))):
                left -= len(chunk)
            raise BadRequest(f"Dosya çok büyük (en fazla {limit >> 20} MB)", 413)
        raw = self.rfile.read(n)
        self.close_connection = keep
        return raw

    @staticmethod
    def _parse_json(raw: bytes) -> dict:
        try:
            req = json.loads(raw or b"{}")
        except ValueError:          # bozuk JSON ya da bozuk karakter kodlaması
            raise BadRequest("Geçersiz JSON") from None
        if not isinstance(req, dict):
            raise BadRequest("Geçersiz JSON: nesne bekleniyor")
        for f in ("text", "title"):
            if req.get(f) is not None and not isinstance(req[f], str):
                raise BadRequest(f"'{f}' alanı metin olmalı")
        return req

    @staticmethod
    def _k(value) -> int:
        try:
            return max(1, min(int(value or 10), 30))
        except (TypeError, ValueError):
            raise BadRequest("'k' alanı sayı olmalı") from None

    def _article(self):
        """Tam makale: gövde ham PDF (Content-Type: application/pdf) ya da JSON {"text": tam metin}."""
        import tam_metin
        if EXTRACTOR is None:
            raise BadRequest("Anahtar kelime modeli yüklü değil", 503)
        raw = self._body(tam_metin.MAX_PDF_BYTES)
        if self.headers.get("Content-Type", "").startswith("application/pdf"):
            if not raw.startswith(b"%PDF"):
                raise BadRequest("Bu dosya PDF değil")
            try:
                art, source = tam_metin.from_pdf(raw), "pdf"
            except Exception as exc:  # bozuk/şifreli PDF
                msg = ("PDF şifreli; şifresiz bir kopyasını yükleyin" if "decrypt" in str(exc).lower()
                       else "PDF okunamadı; dosya bozuk ya da eksik inmiş olabilir")
                raise BadRequest(msg) from exc
        else:
            text = normalize(self._parse_json(raw).get("text") or "")
            if len(text.strip()) < 200:
                raise BadRequest("Metin çok kısa; tam makale metnini yapıştırın")
            art, source = tam_metin.from_text(text), "text"
        if not art.body.strip():
            return self._json({"error": "Makaleden metin çıkarılamadı. Dosya taranmış (resim) bir PDF olabilir.",
                               "article": art.to_json()}, 422)
        m = re.search(r"[?&]k=(\d+)", self.path)
        res = EXTRACTOR.extract_article(art, k=self._k(m.group(1)) if m else 10, k_absent=5)
        resp = {"source": source, "article": art.to_json(), "title": art.title, "text": art.body,
                "keywords": res["present"], "absent_keywords": res["absent"], "sections": res["sections"],
                "show_types": is_science(art.abstract() or art.body[:3000])}
        if art.author_keywords:
            resp["author_comparison"] = compare_keywords(res, art.author_keywords, art.body, art.title)
        self._json(resp)

    def _tag(self):
        from tam_metin import clean_abstract_input
        req = self._parse_json(self._body(5 << 20))
        text, title = normalize(req.get("text") or ""), normalize(req.get("title") or "").strip()
        if not text.strip():
            raise BadRequest("Metin boş")
        if len(text) > 50_000:
            raise BadRequest("Metin çok uzun (en fazla 50 000 karakter)")
        gold, author = req.get("gold"), req.get("author_keywords") or []
        if isinstance(author, str):
            author = [x.strip() for x in re.split(r"[;,]", author) if x.strip()]
        from_text = False
        if not gold:  # altın etiketli örneklerde karakter konumları değişmemeli
            text, found = clean_abstract_input(text)
            if found and not author:
                author, from_text = found, True
            if not text.strip():
                raise BadRequest("Metinde yalnızca başlık/anahtar kelime satırı var; özeti de yapıştırın")
        out = {}
        for key, model in MODELS.items():
            spans = tag_text(model, text)
            out[key] = {"spans": spans}
            if gold:
                out[key]["score"] = score(gold, spans)
        resp = {"text": text, "title": title, "results": out, "author_from_text": from_text,
                "show_types": bool(gold) or is_science(text)}
        if EXTRACTOR is not None:
            kws = EXTRACTOR.extract(text, title, k=self._k(req.get("k")), k_absent=5)
            resp["keywords"] = kws["present"]
            resp["absent_keywords"] = kws["absent"]
            if author:
                resp["author_comparison"] = compare_keywords(kws, [str(a) for a in author], text, title)
        self._json(resp)

    def do_POST(self):  # noqa: N802
        routes = {"/api/article": self._article, "/api/tag": self._tag}
        try:
            handler = routes.get(self.path.split("?")[0])
            if handler is None:
                self.close_connection = True
                raise BadRequest("Bulunamadı", 404)
            handler()
        except BadRequest as exc:
            self._json({"error": str(exc)}, exc.code)
        except (BrokenPipeError, ConnectionResetError):
            pass                    # kullanıcı sayfayı kapattı
        except Exception:           # beklenmeyen hata: bağlantıyı koparmak yerine kullanıcıya söyle, ayrıntıyı pencereye yaz
            traceback.print_exc()
            self._json({"error": "Beklenmeyen bir hata oluştu; ayrıntısı uygulama penceresinde."}, 500)

    def log_message(self, fmt, *args):
        pass


class Server(ThreadingHTTPServer):
    request_queue_size = 128    # varsayılan 5: aynı anda gelen istekler "bağlantı kapatıldı" hatası alıyordu


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8000)
    ap.add_argument("--no-browser", action="store_true")
    ap.add_argument("--no-embeddings", action="store_true", help="Gömme modelini yükleme (daha hızlı açılış)")
    args = ap.parse_args()
    load_models(not args.no_embeddings)
    load_examples()
    server = Server(("127.0.0.1", args.port), Handler)
    url = f"http://localhost:{args.port}"
    print(f"Arayüz hazır: {url}   (durdurmak için Ctrl+C)", flush=True)
    if not args.no_browser:
        threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nKapatıldı.")


if __name__ == "__main__":
    main()
