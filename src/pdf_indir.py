"""DergiPark'tan rastgele Türkçe makale PDF'leri indirir (tam makale modunu ayarlama/test için).

Seçim tarafsız ve tekrarlanabilir: DergiPark'ın açık OAI-PMH arayüzünden verilen tarih aralığındaki
Türkçe makale kayıtları toplanır, sabit tohumla karıştırılır ve sırayla indirilir; elle seçim yapılmaz.

    cd src
    python pdf_indir.py ..\\data\\pdf_test2 --n 20 --from 2026-09-01 --until 2026-12-15 --seed 2026
"""
from __future__ import annotations

import argparse
import json
import random
import re
import time
import urllib.request
from pathlib import Path

OAI = "https://dergipark.org.tr/api/public/oai/"
UA = {"User-Agent": "Mozilla/5.0 (akademik ders projesi)"}


def get(url: str, timeout=60, tries=5) -> bytes:
    import urllib.error
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == tries - 1:
                raise
            wait = int(e.headers.get("Retry-After") or 0) or 15 * (i + 1)
            print(f"   sunucu yoğun (429), {wait} sn bekleniyor…", flush=True)
            time.sleep(min(wait, 120))


def harvest(frm: str, until: str, max_pages: int = 8) -> list[dict]:
    recs, url = [], f"{OAI}?verb=ListRecords&metadataPrefix=oai_dc&from={frm}&until={until}"
    for _ in range(max_pages):
        xml = get(url).decode("utf-8", "replace")
        for rec in re.findall(r"<record>(.*?)</record>", xml, re.S):
            lang = re.search(r"<dc:language>([^<]+)</dc:language>", rec)
            title = re.search(r'<dc:title xml:lang="tr-TR">\s*<!\[CDATA\[(.*?)\]\]>', rec, re.S)
            page = re.search(r"<dc:identifier>(https://dergipark\.org\.tr/\w+/pub/[^<]+/article/(\d+))</dc:identifier>", rec)
            typ = re.search(r"<dc:type>([^<]+)</dc:type>", rec)
            if lang and lang.group(1).strip() == "tr" and title and page and typ and typ.group(1).endswith("article"):
                recs.append({"id": page.group(2), "url": page.group(1).replace("/en/pub/", "/tr/pub/"),
                             "title": title.group(1).strip()})
        tok = re.search(r"<resumptionToken[^>]*>([^<]+)</resumptionToken>", xml)
        if not tok:
            break
        url = f"{OAI}?verb=ListRecords&resumptionToken={tok.group(1).strip()}"
        time.sleep(4)
    return recs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--n", type=int, default=20)
    ap.add_argument("--from", dest="frm", default="2026-09-01")
    ap.add_argument("--until", default="2026-12-15")
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--exclude", default=[], nargs="+", help="bu klasörlerdeki PDF'lerin makale numaraları atlanır")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    skip = set()
    for folder in args.exclude:
        for f in Path(folder).glob("*.pdf"):
            skip.update(re.findall(r"(\d{7})", f.name))
    recs = harvest(args.frm, args.until)
    uniq = {r["id"]: r for r in recs if r["id"] not in skip}
    pool = sorted(uniq.values(), key=lambda r: r["id"])
    random.Random(args.seed).shuffle(pool)
    print(f"{len(recs)} Türkçe kayıt, {len(pool)} aday (karıştırıldı, tohum {args.seed})", flush=True)
    log, got = [], 0
    for r in pool:
        if got >= args.n:
            break
        try:
            html = get(r["url"]).decode("utf-8", "replace")
            m = re.search(r"/tr/download/article-file/(\d+)", html)
            if not m:
                log.append({**r, "durum": "PDF bağlantısı yok"}); continue
            data = get(f"https://dergipark.org.tr/tr/download/article-file/{m.group(1)}", timeout=120)
            if not data.startswith(b"%PDF") or len(data) > 30 * 1024 * 1024:
                log.append({**r, "durum": "PDF değil / çok büyük"}); continue
            (out / f"dergipark-{r['id']}.pdf").write_bytes(data)
            got += 1
            log.append({**r, "durum": "indirildi", "kb": len(data) // 1024})
            print(f"{got:2d}. {r['id']} {r['title'][:80]}", flush=True)
        except Exception as exc:
            log.append({**r, "durum": f"hata: {exc}"})
        time.sleep(5)   # siteyi yormamak için
    (out / "secim_kaydi.json").write_text(json.dumps({"seed": args.seed, "from": args.frm, "until": args.until,
                                                      "kayitlar": log}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{got} PDF indirildi → {out}")


if __name__ == "__main__":
    main()
