"""Item-level descriptive statistics for Survey 1 and Survey 2.

Reads a survey's raw response export (CSV, one row per participant) and writes
summary.csv with one row per closed-ended item. The raw responses are not
included in this repository; see the main README.

Usage:
    python descriptives.py RAW_RESPONSES.csv OUTPUT_summary.csv
"""
import csv
import math
from decimal import Decimal, ROUND_HALF_UP
import re
import sys
from collections import Counter

SKIP_HEADER = re.compile(r"(timestamp|participant id|^please explain|^column \d+$|additional concerns|consent to take part)", re.I)
MULTI_SELECT = re.compile(r"select all that apply", re.I)
AGREE = {"agree", "strongly agree", "somewhat agree"}
DISAGREE = {"disagree", "strongly disagree", "somewhat disagree"}


def clean(h):
    return re.sub(r"\s+", " ", h).strip()


def r2(x, places=2):
    """Round half up, as in the paper (e.g., 4.425 -> 4.43)."""
    q = Decimal(1).scaleb(-places)
    return float(Decimal(repr(x)).quantize(q, rounding=ROUND_HALF_UP))


def wilson(k, n, z=1.96):
    if n == 0:
        return ("", "")
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    m = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (r2(c - m, 3), r2(c + m, 3))


RATING_WORDS = {"not at all": 1, "slightly": 2, "moderately": 3, "very": 4, "completely": 5}


def to_rating(values):
    """Map the verbal 1-5 scale used in some Survey 2 items to numbers."""
    vals = [v.strip() for v in values if v.strip()]
    if vals and all(v.lower() in RATING_WORDS for v in vals):
        return [str(RATING_WORDS[v.strip().lower()]) if v.strip() else "" for v in values]
    return values


def is_num(v):
    try:
        float(v)
        return True
    except ValueError:
        return False


def summarize(header, values):
    vals = [v.strip() for v in values if v.strip()]
    if not vals:
        return []
    if all(is_num(v) for v in vals):
        x = [float(v) for v in vals]
        n = len(x)
        mean = sum(x) / n
        sd = math.sqrt(sum((v - mean) ** 2 for v in x) / (n - 1)) if n > 1 else 0.0
        if header.lower().startswith("age"):
            return [dict(item=header, type="numeric", n=n, mean=r2(mean), sd=r2(sd),
                         level="", count="", k_4_or_5="", prop_4_or_5="", ci95_low="", ci95_high="")]
        k = sum(1 for v in x if v >= 4)
        lo, hi = wilson(k, n)
        return [dict(item=header, type="rating_1to5", n=n, mean=r2(mean), sd=r2(sd),
                     level="", count="", k_4_or_5=k, prop_4_or_5=r2(k / n, 3), ci95_low=lo, ci95_high=hi)]
    if MULTI_SELECT.search(header):
        c = Counter(opt.strip() for v in vals for opt in v.split(", "))
        n = len(vals)
    else:
        c = Counter(vals)
        n = len(vals)
    rows = []
    for level, cnt in sorted(c.items(), key=lambda t: -t[1]):
        lo, hi = wilson(cnt, n)
        rows.append(dict(item=header, type="categorical", n=n, mean="", sd="", level=level, count=cnt,
                         k_4_or_5="", prop_4_or_5=r2(cnt / n, 3), ci95_low=lo, ci95_high=hi))
    levels = {l.lower() for l in c}
    if levels & AGREE or levels & DISAGREE:
        for name, group in (("AGREE (any)", AGREE), ("DISAGREE (any)", DISAGREE)):
            k = sum(cnt for l, cnt in c.items() if l.lower() in group)
            lo, hi = wilson(k, n)
            rows.append(dict(item=header, type="categorical", n=n, mean="", sd="", level=name, count=k,
                             k_4_or_5="", prop_4_or_5=r2(k / n, 3), ci95_low=lo, ci95_high=hi))
    return rows


def main(src, dst):
    with open(src, encoding="utf-8") as f:
        rows = list(csv.reader(f))
    header, data = rows[0], [r for r in rows[1:] if any(c.strip() for c in r)]
    out = []
    for i, h in enumerate(header):
        h = clean(h)
        if not h or SKIP_HEADER.search(h):
            continue
        col = to_rating([r[i] if i < len(r) else "" for r in data])
        nonempty = [v for v in col if v.strip()]
        # free-text columns: mostly unique, non-numeric answers
        if nonempty and not all(is_num(v) for v in nonempty) and len(set(nonempty)) > 0.5 * len(nonempty) and not MULTI_SELECT.search(h):
            continue
        for r in summarize(h, col):
            r["column"] = i + 1
            out.append(r)
    fields = ["column", "item", "type", "n", "mean", "sd", "k_4_or_5", "prop_4_or_5", "level", "count", "ci95_low", "ci95_high"]
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(out)
    print(f"{dst}: {len(out)} rows from {len(data)} participants")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
