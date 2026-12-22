"""Terim sınırı ve türü için F1 ölçümü.

  * Sınır F1     : tahmin edilen aralık altın aralıkla birebir aynı mı? (tür yok sayılır)
  * Tür F1       : aralık + tür (Süreç / Görev / Malzeme) birlikte doğru mu?
  * Kısmi örtüşme: tahmin altın terimle en az bir token paylaşıyor mu?
"""
from __future__ import annotations

from collections import Counter

TYPES = ["Süreç", "Görev", "Malzeme"]
Span = tuple[int, int, int, str]  # (cümle_no, başlangıç, bitiş[hariç], tür)


def bio_to_spans(tags: list[str], sent_idx: int = 0) -> list[Span]:
    spans, start, typ = [], None, None
    for i, tag in enumerate(list(tags) + ["O"]):
        if tag == "O" or tag.startswith("B-") or (tag.startswith("I-") and tag[2:] != typ):
            if start is not None:
                spans.append((sent_idx, start, i, typ))
                start, typ = None, None
            if tag != "O":
                start, typ = i, tag[2:]
    return spans


def all_spans(tag_seqs: list[list[str]]) -> list[Span]:
    return [sp for k, tags in enumerate(tag_seqs) for sp in bio_to_spans(tags, k)]


def prf(tp: float, n_pred: int, n_gold: int) -> dict:
    p = tp / n_pred if n_pred else 0.0
    r = tp / n_gold if n_gold else 0.0
    f = 2 * p * r / (p + r) if p + r else 0.0
    return {"P": p, "R": r, "F1": f, "tp": tp, "pred": n_pred, "gold": n_gold}


def _overlap_tp(gold: list[Span], pred: list[Span]) -> int:
    by_sent: dict[int, list[Span]] = {}
    for g in gold:
        by_sent.setdefault(g[0], []).append(g)
    used, tp = set(), 0
    for p in pred:
        for g in by_sent.get(p[0], []):
            if g not in used and p[1] < g[2] and g[1] < p[2]:
                used.add(g)
                tp += 1
                break
    return tp


def evaluate(gold_tags: list[list[str]], pred_tags: list[list[str]]) -> dict:
    gold, pred = all_spans(gold_tags), all_spans(pred_tags)
    g_b, p_b = Counter(s[:3] for s in gold), Counter(s[:3] for s in pred)
    res = {
        "boundary": prf(sum((g_b & p_b).values()), len(pred), len(gold)),
        "strict": prf(sum((Counter(gold) & Counter(pred)).values()), len(pred), len(gold)),
        "overlap": prf(_overlap_tp(gold, pred), len(pred), len(gold)),
        "per_type": {},
    }
    for t in TYPES:
        gt = Counter(s for s in gold if s[3] == t)
        pt = Counter(s for s in pred if s[3] == t)
        res["per_type"][t] = prf(sum((gt & pt).values()), sum(pt.values()), sum(gt.values()))
    res["strict_macro_F1"] = sum(v["F1"] for v in res["per_type"].values()) / len(TYPES)
    return res


def format_report(name: str, r: dict) -> str:
    lines = [f"### {name}", "", "| Ölçüt | P | R | F1 |", "|---|---|---|---|"]
    for key, label in [("boundary", "Sınır (tür yok)"), ("strict", "Sınır + tür"), ("overlap", "Kısmi örtüşme")]:
        m = r[key]
        lines.append(f"| {label} | {m['P']:.3f} | {m['R']:.3f} | **{m['F1']:.3f}** |")
    for t, m in r["per_type"].items():
        lines.append(f"| └ {t} ({m['gold']} terim) | {m['P']:.3f} | {m['R']:.3f} | {m['F1']:.3f} |")
    lines.append(f"| Makro F1 (türler) | | | {r['strict_macro_F1']:.3f} |")
    return "\n".join(lines)
