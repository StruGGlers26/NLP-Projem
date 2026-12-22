"""Sunucu dayanıklılık testi: uygulamayı ayrı bir portta başlatır; bozuk, uç ve eşzamanlı istekler gönderir.

    cd src
    python sunucu_testi.py

Beklenti: her istek JSON yanıt alır (hatalı girdide 4xx + anlaşılır mesaj); bağlantı kopmaz, sunucu çökmez.
"""
from __future__ import annotations

import http.client
import json
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

from tr_corpus import ROOT

PORT = 8013
TEXT = ("Bu çalışmada yapay sinir ağları ile beton basınç dayanımı tahmin edilmiştir. Uçucu kül katkılı beton numuneleri "
        "üretilmiş ve basınç deneyi yapılmıştır. Yapay sinir ağları modeli yüksek doğruluk sağlamıştır. ")


def call(method: str, path: str, body: bytes | None = None, ctype: str = "application/json", headers: dict | None = None):
    c = http.client.HTTPConnection("127.0.0.1", PORT, timeout=90)
    try:
        c.request(method, path, body=body, headers={"Content-Type": ctype, **(headers or {})})
        r = c.getresponse()
        raw = r.read()
        try:
            return r.status, json.loads(raw)
        except ValueError:
            return r.status, None
    except Exception as e:
        return 0, {"error": f"BAĞLANTI: {type(e).__name__}: {e}"}
    finally:
        c.close()


def js(x) -> bytes:
    return json.dumps(x, ensure_ascii=False).encode("utf-8")


def main() -> int:
    log = tempfile.TemporaryFile()
    srv = subprocess.Popen([sys.executable, "-u", "app.py", "--port", str(PORT), "--no-browser"], stdout=log, stderr=log,
                           env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    bad = []
    try:
        for _ in range(90):
            st, r = call("GET", "/api/models")      # ek öneri modeli de yüklensin ki sonuçlar karşılaştırılabilsin
            if st == 200 and r.get("embeddings_state") != "loading":
                break
            time.sleep(1)
        pdfs = list((ROOT / "data").glob("pdf_*/*.pdf"))
        if not pdfs:
            raise SystemExit("Bu test için data/pdf_test klasörüne en az bir makale PDF'i koyun.")
        pdf = min(pdfs, key=lambda p: p.stat().st_size).read_bytes()
        from pypdf import PdfWriter
        import io
        w, buf = PdfWriter(), io.BytesIO()
        w.add_blank_page(300, 300)
        w.write(buf)
        blank = buf.getvalue()
        w.encrypt("x")
        buf = io.BytesIO()
        w.write(buf)
        P, A = "application/pdf", "/api/article?k=10"
        cases = [  # ad, beklenen durum, istek
            ("ilk istek PDF", 200, ("POST", A, pdf, P)),
            ("normal özet", 200, ("POST", "/api/tag", js({"text": TEXT, "title": "Beton"}))),
            ("boş gövde", 400, ("POST", "/api/tag", b"")),
            ("bozuk JSON", 400, ("POST", "/api/tag", b"{bozuk")),
            ("JSON liste", 400, ("POST", "/api/tag", b"[1,2]")),
            ("metin sayı", 400, ("POST", "/api/tag", js({"text": 123}))),
            ("k harf", 400, ("POST", "/api/tag", js({"text": TEXT, "k": "abc"}))),
            ("k negatif", 200, ("POST", "/api/tag", js({"text": TEXT, "k": -3}))),
            ("yazar kelimesi düz metin", 200, ("POST", "/api/tag", js({"text": TEXT, "author_keywords": "beton, uçucu kül"}))),
            ("yalnız noktalama", 200, ("POST", "/api/tag", js({"text": "... !!! ???"}))),
            ("yalnız emoji", 200, ("POST", "/api/tag", js({"text": "😀 😀"}))),
            ("geçersiz UTF-8", 400, ("POST", "/api/tag", b'{"text": "\xff\xfe"}')),
            ("çok uzun özet", 400, ("POST", "/api/tag", js({"text": TEXT * 400}))),
            ("makale JSON liste", 400, ("POST", A, b"[1]")),
            ("makale metni sayı", 400, ("POST", A, js({"text": 5}))),
            ("PDF olmayan dosya", 400, ("POST", A, b"merhaba" * 100, P)),
            ("yarım PDF", 400, ("POST", A, pdf[: len(pdf) // 3], P)),
            ("boş sayfalı PDF", 422, ("POST", A, blank, P)),
            ("şifreli PDF", 400, ("POST", A, buf.getvalue(), P)),
            ("31 MB dosya", 413, ("POST", A, b"%PDF" + b"0" * (31 << 20), P)),
            ("k=0", 200, ("POST", "/api/article?k=0", js({"text": TEXT * 5}))),
            ("olmayan adres", 404, ("POST", "/api/yok", b"{}")),
            ("bozuk Content-Length", 400, ("POST", "/api/tag", None, "application/json", {"Content-Length": "abc"})),
        ]
        for name, want, args in cases:
            st, r = call(*args)
            ok = st == want and (st == 200 or bool(r and r.get("error")))
            if not ok:
                bad.append(name)
            print(f"{'  ok ' if ok else 'HATA '} {name}: {st} (beklenen {want}) {'' if st == 200 else (r or {}).get('error', '')[:90]}", flush=True)
        ref = call("POST", "/api/tag", js({"text": TEXT, "title": "Beton"}))[1]
        key = lambda r: [k["keyword"] for k in (r or {}).get("keywords", [])]
        jobs = [("POST", "/api/tag", js({"text": TEXT, "title": "Beton"}))] * 24 + [("POST", A, pdf, P)] * 4
        with ThreadPoolExecutor(8) as ex:
            res = list(ex.map(lambda a: call(*a), jobs))
        fails = [r for r in res if r[0] != 200]
        diff = sum(key(r[1]) != key(ref) for r in res[:24] if r[0] == 200)
        print(f"{'  ok ' if not fails and not diff else 'HATA '} 28 eşzamanlı istek: {len(fails)} başarısız, {diff} farklı sonuç", fails[:2])
        if fails or diff:
            bad.append("eşzamanlı")
        alive = call("GET", "/api/models")[0] == 200
        print("sunucu ayakta:", alive)
        log.seek(0)
        err = [x for x in log.read().decode("utf-8", "replace").splitlines() if "Error" in x or "Exception" in x]
        print("sunucu günlüğündeki hatalar:", len(err), sorted(set(err))[:12])
    finally:
        srv.kill()
    print(f"\n{'TÜMÜ GEÇTİ' if not bad else 'BAŞARISIZ: ' + ', '.join(bad)}")
    return int(bool(bad))


if __name__ == "__main__":
    sys.exit(main())
