"""Makale makale teşhis: yazarın her anahtar kelimesi bulundu mu, bulunmadıysa HANGİ aşamada kayboldu?

    cd src
    python teshis.py <pdf klasörü> <çıktı.json> [1/2]      # 1/2: klasörün birinci yarısı (paralel çalıştırmak için)

Durumlar: bulundu / ek öneride / kısmen / kaçırıldı. Kaçırma nedenleri aşağıdaki diagnose() içinde.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import tam_metin
from anahtar import STOP, VERB_END, KeywordExtractor, _contains, extract_candidates, keyword_key, partial_match
from bio_alan import load_bio
from govde import occurrences, root_key, rooted_tokens
from tr_corpus import ROOT
from tr_silver import KeywordTyper, load_seed
from tr_text import tokenize, tr_lower


def watch(ex) -> dict:
    """Çıkarıcının ara sonuçlarını (havuz, puanlar) kaydeder; davranışı değiştirmez."""
    log: dict = {"rank": [], "choose": None}
    rank, choose = ex._rank, ex._choose

    def _rank(cands, *a, **kw):
        r = rank(cands, *a, **kw)
        log["rank"].append((cands, r[0], set(r[1] or r[0])))
        return r

    def _choose(cands, score, k):
        log["choose"] = (cands, score)
        return choose(cands, score, k)
    ex._rank, ex._choose = _rank, _choose
    return log


def diagnose(kw: str, art, res: dict, log: dict, toks: list, abs_toks: list) -> dict:
    key, rk = keyword_key(kw), root_key(kw)
    pres, abst = res["present"], res["absent"]
    row = {"kw": kw}
    for i, x in enumerate(pres):
        if tuple(x["key"]) == key or root_key(x["keyword"]) == rk:
            return {**row, "durum": "bulundu", "sira": i + 1}
    for i, x in enumerate(abst):
        if tuple(x["key"]) == key or root_key(x["keyword"]) == rk:
            return {**row, "durum": "ek öneride", "sira": i + 1}
    part = next(((i + 1, x["keyword"]) for i, x in enumerate(pres)
                 if partial_match(tuple(x["key"]), key) or partial_match(root_key(x["keyword"]), rk)), None)
    row["durum"] = "kısmen" if part else "kaçırıldı"
    if part:
        row["kismi"] = part
    n_body, n_abs = len(occurrences(kw, toks)), len(occurrences(kw, abs_toks))
    row["gecis"] = [n_abs, n_body]
    cands, score = log["choose"]
    a_cands, a_score, a_pool = log["rank"][0]
    if not n_body and key not in cands:
        words = [w for w in rk if len(w) > 2]
        have = {t[1] for t in toks}
        row["neden"] = "metinde yok (kelimeleri ayrı ayrı var)" if words and all(w in have for w in words) else "metinde yok"
        return row
    if key not in cands:
        ws = [tr_lower(t) for t, _, _ in tokenize(kw) if any(c.isalnum() for c in t)]
        stop = [w for w in ws if w in STOP]
        if stop:
            row["neden"] = f"aday olamıyor: durak kelime ({', '.join(stop)})"
        elif len(ws) > 4:
            row["neden"] = "aday olamıyor: 4 kelimeden uzun"
        elif VERB_END.search(ws[-1]):
            row["neden"] = "aday olamıyor: fiil süzgeci"
        else:
            row["neden"] = "ek yapısı: kök bulucu eşleştiremedi"
        return row
    if key in score:
        order = sorted(score, key=lambda x: -score[x])
        r = order.index(key) + 1
        block = next((x["keyword"] for x in pres if _contains(tuple(x["key"]), key) or _contains(key, tuple(x["key"]))), None)
        row["puan_sirasi"], row["puan"] = r, round(score[key], 4)
        row["neden"] = f"iç içe: '{block}' seçildiği için elendi" if block and r <= 25 else f"sıralamada geride ({r}. sıra)"
    elif key in a_pool:
        row["neden"] = "gösterim süzgeci eledi"
    elif key in a_cands:
        row["neden"] = "özette var ama aday havuzuna giremedi"
    else:
        row["neden"] = f"özette yok, yalnız gövdede ({cands[key].tf} kez)"
    return row


def main():
    folder, out = Path(sys.argv[1]), Path(sys.argv[2])
    part = tuple(map(int, sys.argv[3].split("/"))) if len(sys.argv) > 3 else (1, 1)
    from app import tag_text
    ex = KeywordExtractor(ROOT / "models", typer=KeywordTyper(load_seed()))
    models = load_bio(ROOT / "models")
    log, rows = watch(ex), []
    for f in sorted(folder.glob("*.pdf"))[part[0] - 1::part[1]]:
        art = tam_metin.from_pdf(f.read_bytes())
        log["rank"].clear()
        r = {"dosya": f.name, "baslik": art.title, "sayfa": art.pages, "ozet": art.abstract() or "", "govde_uzunluk": len(art.body),
             "bolumler": [s.name for s in art.sections], "uyarilar": art.warnings, "yazar": art.author_keywords}
        if not art.body.strip():
            rows.append({**r, "oneriler": [], "ek": [], "teshis": [], "bio": {}})
            continue
        res = ex.extract_article(art, k=10, k_absent=5)
        toks = rooted_tokens(art.title + " . " + art.body)
        abs_toks = rooted_tokens(art.title + " . " + (art.abstract() or ""))
        r["oneriler"] = [[x["keyword"], x["score"], x["tf"], x["type"]] for x in res["present"]]
        r["ek"] = [x["keyword"] for x in res["absent"]]
        r["teshis"] = [diagnose(k, art, res, log, toks, abs_toks) for k in art.author_keywords if keyword_key(k)]
        r["bio"] = {k: [[s["text"], s["type"]] for s in tag_text(m, art.abstract() or "")] for k, m in models.items()}
        rows.append(r)
        print(f.name, [(t["kw"], t["durum"], t.get("neden", "")) for t in r["teshis"]], flush=True)
    out.write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
