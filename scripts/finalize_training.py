"""After an overnight run, summarise the learning curves + final metrics into a
tracked RESULTS.md and copy the trained checkpoint into trained_model/ so the
persisted model and its report live in the repo (runs/ is gitignored).

Usage: python scripts/finalize_training.py [run_dir]
"""
from __future__ import annotations

import csv
import json
import os
import shutil
import sys
import time
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUN = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "runs", "train-5h")
OUT_MODEL = os.path.join(ROOT, "trained_model")
RESULTS = os.path.join(ROOT, "RESULTS.md")


def _f(x, d=0.0):
    try:
        return float(x)
    except Exception:
        return d


def main():
    csv_path = os.path.join(RUN, "trojans.csv")
    status_path = os.path.join(RUN, "status.json")
    if not os.path.isfile(csv_path):
        print("no trojans.csv; nothing to finalize")
        return 1

    # stream the csv, bucket rows into 10 windows for learning curves
    rows = []
    with open(csv_path, newline="") as f:
        for r in csv.DictReader(f):
            rows.append(r)
    n = len(rows)
    if n == 0:
        print("empty csv")
        return 1
    W = 10
    size = max(1, n // W)
    windows = []
    for i in range(0, n, size):
        chunk = rows[i:i + size]
        if not chunk:
            continue
        det = sum(1 for r in chunk if _f(r.get("detector_prob")) >= 0.5) / len(chunk)
        acc = sum(1 for r in chunk if str(r.get("accepted")) == "True") / len(chunk)
        fixn = sum(1 for r in chunk if str(r.get("fix_neutralised")) == "True") / len(chunk)
        windows.append({
            "from_step": chunk[0].get("step"),
            "reward": round(sum(_f(r.get("reward")) for r in chunk) / len(chunk), 3),
            "evasion": round(sum(_f(r.get("evasion")) for r in chunk) / len(chunk), 3),
            "impact": round(sum(_f(r.get("impact")) for r in chunk) / len(chunk), 3),
            "stealth": round(sum(_f(r.get("stealth_score")) for r in chunk) / len(chunk), 3),
            "det_rate": round(det, 3),
            "acc_rate": round(acc, 3),
            "fix_rate": round(fixn, 3),
        })

    accepted = [r for r in rows if str(r.get("accepted")) == "True"]
    cov_t = len(set(r.get("target") for r in accepted))
    cov_tr = len(set(r.get("trigger") for r in accepted))
    cov_p = len(set(r.get("payload") for r in accepted))
    top = sorted(accepted, key=lambda r: _f(r.get("reward")), reverse=True)[:8]
    status = {}
    if os.path.isfile(status_path):
        status = json.load(open(status_path))

    # copy the trained model into the tracked folder
    os.makedirs(OUT_MODEL, exist_ok=True)
    for fn in ("checkpoint.pkl", "checkpoint.json"):
        src = os.path.join(RUN, fn)
        if os.path.isfile(src):
            shutil.copyfile(src, os.path.join(OUT_MODEL, fn))

    first, last = windows[0], windows[-1]
    md = []
    md.append("# TrojanForge — overnight training results\n")
    md.append(f"_Generated {time.strftime('%Y-%m-%d %H:%M %Z')}; run `{os.path.basename(RUN)}` "
              f"(rtl-only mode), {n:,} Trojans logged across {status.get('steps','?')} steps._\n")
    md.append("## Final metrics\n")
    md.append(f"- **Steps trained:** {status.get('steps','?')}")
    md.append(f"- **Detector (Hunt):** acc {status.get('hunt',{}).get('acc','?')}, "
              f"precision {status.get('hunt',{}).get('precision','?')}, "
              f"recall {status.get('hunt',{}).get('recall','?')} "
              f"(trained on {status.get('hunt',{}).get('seen','?'):,} examples)"
              if isinstance(status.get('hunt',{}).get('seen'), int) else
              f"- **Detector (Hunt):** {status.get('hunt','?')}")
    md.append(f"- **Fixer:** {status.get('fix','?')}")
    md.append(f"- **Best design reward:** {status.get('best',{}).get('reward','?')}")
    md.append(f"- **Coverage (accepted Trojans):** {cov_t} hardware targets, "
              f"{cov_tr} trigger types, {cov_p} payload types\n")

    md.append("## Learning curves (first → last decile of the run)\n")
    md.append("| window @step | reward | evasion | impact | stealth | detect-rate | accept-rate | fix-rate |")
    md.append("|---|---|---|---|---|---|---|---|")
    for w in windows:
        md.append(f"| {w['from_step']} | {w['reward']} | {w['evasion']} | {w['impact']} | "
                  f"{w['stealth']} | {w['det_rate']} | {w['acc_rate']} | {w['fix_rate']} |")
    md.append("")
    md.append(f"**Trend:** reward {first['reward']}→{last['reward']}, "
              f"impact {first['impact']}→{last['impact']}, "
              f"accept-rate {first['acc_rate']}→{last['acc_rate']}, "
              f"fix-rate {first['fix_rate']}→{last['fix_rate']}, "
              f"detector catch-rate {first['det_rate']}→{last['det_rate']} "
              f"(an arms race: the detector's rate dips when the generator finds new evasion, then recovers).\n")

    md.append("## Top accepted designs (by reward)\n")
    md.append("| target | trigger | payload | stealth | reward | evasion | impact |")
    md.append("|---|---|---|---|---|---|---|")
    for r in top:
        md.append(f"| {r.get('target')} | {r.get('trigger')} | {r.get('payload')} | "
                  f"{r.get('stealth')} | {r.get('reward')} | {r.get('evasion')} | {r.get('impact')} |")
    md.append("")
    md.append("## Trained model\n")
    md.append("`trained_model/checkpoint.pkl` holds the trained Hide/Hunt/Fix weights. "
              "Resume or use them with:\n")
    md.append("```powershell")
    md.append("python -m trojan_forge --rtl-only --load trained_model --run-dir runs\\resume")
    md.append("python -m trojan_forge task --target feistel_crypto_core --payload key_exfiltration --load trained_model")
    md.append("```")
    with open(RESULTS, "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print(f"wrote {RESULTS} and {OUT_MODEL}/checkpoint.pkl ({n} rows, {len(windows)} windows)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
