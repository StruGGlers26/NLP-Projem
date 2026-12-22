"""teshis.py çıktılarından okunur rapor: her makale için önce → sonra durumu.

    python teshis_rapor.py <rapor.md> "Küme adı=önce1.json,önce2.json=sonra.json" ...
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

from anahtar import keyword_key

MARK = {"bulundu": "✓", "ek öneride": "✓ (ek)", "kısmen": "≈", "kaçırıldı": "✗"}


def read(files: str) -> dict:
    return {r["dosya"]: r for f in files.split(",") for r in json.loads(Path(f).read_text(encoding="utf-8"))}


def cause(t: dict) -> str:
    """Kaçırma nedeninin kısa grubu (özet tablosu için)."""
    n = t.get("neden", "")
    if n.startswith("sıralamada"):
        return "sıralamada geride"
    if n.startswith("özette yok"):
        return "özette yok, yalnız gövdede"
    return re.sub(r"\s*[:(].*", "", n)


def verdict(rows: list[dict]) -> str:
    """Sonuç satırı: ne kadar başarılı, kalan sorun nerede?"""
    c = Counter(t["durum"] for t in rows)
    n, ok = len(rows), c["bulundu"] + c["ek öneride"]
    reach = [t for t in rows if t["durum"] in ("kısmen", "kaçırıldı") and not t.get("neden", "").startswith("metinde yok")]
    level = "iyi" if ok / n >= 0.6 else "orta" if ok / n >= 0.3 or (ok + c["kısmen"]) / n >= 0.6 else "zayıf"
    txt = f"**{level}** — yazarın {n} kelimesinden {ok} tanesi bulundu, {c['kısmen']} tanesi kısmen"
    if reach:
        txt += f"; metinde olup bulunamayan {len(reach)}"
    return txt + "."


def f1(r: dict, k: int) -> float:
    gold = {keyword_key(x) for x in r["yazar"]} - {()}
    pred = [keyword_key(x[0]) for x in r["oneriler"]][:k]
    return 2 * len(set(pred) & gold) / (k + len(gold))


def main():
    out, sets = Path(sys.argv[1]), [a.split("=") for a in sys.argv[2:]]
    body, table, causes = [], [], {"önce": Counter(), "sonra": Counter()}
    for name, before, after in sets:
        E, Y = read(before), read(after)
        docs = [d for d in Y if d in E and Y[d]["teshis"] and E[d]["teshis"]]
        n = {}
        for label, S in (("önce", E), ("sonra", Y)):
            rows = [t for d in docs for t in S[d]["teshis"]]
            causes[label].update(cause(t) for t in rows if t["durum"] in ("kısmen", "kaçırıldı"))
            c = Counter(t["durum"] for t in rows)
            n[label] = (len(rows), c["bulundu"], c["kısmen"], c["kaçırıldı"], c["ek öneride"], sum(len(S[d]["ek"]) for d in docs) / len(docs),
                        *(sum(f1(S[d], k) for d in docs) / len(docs) for k in (5, 10)),
                        sum(len({x[0].lower() for x in S[d]["bio"]["hybrid"]}) for d in docs) / len(docs))
            v = n[label]
            table.append(f"| {name} ({len(docs)} makale) | {label} | {v[0]} | **{v[1]}** | {v[2]} | {v[3]} | {v[4]} | {v[5]:.1f} | {v[6]:.3f} | {v[7]:.3f} | {v[8]:.1f} |")
        body += ["", f"## {name}", ""]
        skipped = [d for d in Y if d not in docs]
        if skipped:
            body += ["Yazar kelimesi ya da metin okunamadığı için değerlendirilemeyenler: " + ", ".join(skipped), ""]
        for i, d in enumerate(docs, 1):
            a, b = E[d], Y[d]
            old = {t["kw"]: t for t in a["teshis"]}
            body += [f"### {i}. {b['baslik'] or '(başlık okunamadı)'}", "", f"`{d}` · {b['sayfa']} sayfa · özet {len(b['ozet'].split())} kelime", "",
                     "Durum: " + verdict(b["teshis"]) + f" (önceki hâl: {sum(t['durum'] in ('bulundu', 'ek öneride') for t in a['teshis'])} bulunmuştu)", "",
                     "| Yazarın kelimesi | Önce | Sonra | Sonra bulunamadıysa neden |", "|---|---|---|---|"]
            for t in b["teshis"]:
                o = old.get(t["kw"], {"durum": "kaçırıldı"})
                fmt = lambda t: MARK[t["durum"]] + (f" {t['sira']}. sıra" if "sira" in t else f" ({t['kismi'][1]})" if "kismi" in t else "")
                body.append(f"| {t['kw']} | {fmt(o)} | {fmt(t)} | {t.get('neden', '').replace('|', '/')} |")
            body += ["", "Öneriler: " + " · ".join(x[0] for x in b["oneriler"]), ""]
            if b["ek"]:
                body += ["Ek öneriler: " + " · ".join(b["ek"]), ""]
            terms = sorted({f"{x[0]} ({x[1][0]})" for x in b["bio"]["hybrid"]})
            body += [f"Terim işaretleme (hibrit): önce {len({x[0] for x in a['bio']['hybrid']})}, şimdi {len(terms)} terim"
                     + (": " + ", ".join(terms[:12]) + (" …" if len(terms) > 12 else "") if terms else ""), ""]
            if b["uyarilar"]:
                body += ["Uyarı: " + "; ".join(map(str, b["uyarilar"])), ""]
    keys = sorted(set(causes["önce"]) | set(causes["sonra"]), key=lambda k: -causes["önce"][k])
    head = ["# Makale makale teşhis", "", "Her PDF'te sistemin 10 önerisi yazarın kendi anahtar kelimeleriyle karşılaştırıldı. `src/teshis.py` ve `src/teshis_rapor.py` üretir.",
            "✓ bulundu · ≈ kısmen (biri diğerinin içinde) · ✗ bulunamadı. Önce = yalnız fen makaleleriyle eğitilmiş hâl, sonra = bütün alanlarla eğitilmiş hâl.",
            "", "## Özet", "", "| Küme | Hâl | Yazar kelimesi | Bulundu | Kısmen | Bulunamadı | Ek öneride | Ek öneri/makale | F1@5 | F1@10 | Terim/özet (BIO) |",
            "|---|---|---|---|---|---|---|---|---|---|---|", *table, "", "## Bulunamayan ve kısmen bulunanların nedenleri", "", "| Neden | Önce | Sonra |", "|---|---|---|",
            *(f"| {k} | {causes['önce'][k]} | {causes['sonra'][k]} |" for k in keys)]
    out.write_text("\n".join(head + body) + "\n", encoding="utf-8")
    print("\n".join(head))


if __name__ == "__main__":
    main()
