#!/usr/bin/env python3
"""Recompute Ho and Whitfill's growth of OpenAI's compute, 2022 to 2025, from their own files.

Source: Ho and Whitfill (2025), "The software intelligence explosion debate needs experiments",
Epoch AI Gradient Updates, 2025-11-14 (key ho2025experiments in research/sources.toml). Its
Appendix C gives g_K ~ 1.3 a year (natural log) "from data on OpenAI's annual compute spend", with
g_L ~ 0.85, eps_K ~ 0.67 and g_A ~ 1.1, and lambda / beta = g_A / (eps_K g_K + (1 - eps_K) g_L).
Their code is github.com/parkerwhitfill/epoch_RRD; code/steady_state.py fits g_K as the
least-squares slope of ln(estimated_total_flops) on the year, 2022 to 2025, in
data/openai_rd_spend_flops.csv, and g_L as the slope of ln(staff) on the decimal year for OpenAI
from 2022 in data/ai_companies/ai_companies_staff_reports.csv.

The repository has two versions of the compute file, both committed on the essay's publication day:
  FIRST  6272466e5b06...  2025-11-14T11:43:59Z  "First commit"
  PINNED 86f8cc092316...  2025-11-14T16:41:55Z  "Update numbers" (E9's HW_COMMIT; besides
         data/openai_rd_spend_flops.csv it changes only the figure and a .DS_Store)
This script fetches both, checks their sha256, and recomputes for each: g_K by the authors' method,
the same growth from the spend columns (nominal and 2025 dollars) and from the end points, g_L,
lambda / beta at the authors' central inputs, Appendix D's (1 - eps_K) lambda / beta, and the compute
share at which that parameter equals 1. It writes nothing; it prints JSON.

Deterministic: no random numbers; files are cached in tools/exp/cache/checks/ (git ignores it) and
refused if their bytes change. Standard library only.
Run: .venv/bin/python tools/checks/check_ho_whitfill_openai.py
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / "tools" / "exp" / "cache" / "checks" / "epoch_rrd"
RAW = "https://raw.githubusercontent.com/parkerwhitfill/epoch_RRD/{commit}/{path}"
COMMITS = {
    "first": "6272466e5b0676368131f76cd1af069f471934a9",
    "pinned": "86f8cc092316640b3a01530aa58784575ef10e2a",
}
SHA256 = {
    ("first", "data/openai_rd_spend_flops.csv"): "1630637983b0851c0a7de655d094cdbb5f73b325dbfaf32bf082efb7ce6bd004",
    ("pinned", "data/openai_rd_spend_flops.csv"): "797673b71fb00333fc9cc6761cdb231e313fe528df4d91d832869e5623f63c63",
    ("first", "data/ai_companies/ai_companies_staff_reports.csv"):
        "15da5af38ea09935f455d97134757bf49ce7de04e3d3111bf66759829437332f",
    ("pinned", "data/ai_companies/ai_companies_staff_reports.csv"):
        "15da5af38ea09935f455d97134757bf49ce7de04e3d3111bf66759829437332f",
    ("pinned", "code/steady_state.py"): "a6207c3b69ed8476b533dc8ed3f5fd8b1f6a94d60a9a10f440ac43bc9af01b79",
}
# Appendix C of the essay, as published (read 2026-11-28).
PUBLISHED = {"g_K": 1.3, "g_L": 0.85, "eps_K": 0.67, "g_A": 1.1}
START, END = 2022, 2025


def fetch(version: str, path: str) -> Path:
    commit = COMMITS[version]
    local = CACHE / commit[:12] / path
    if not local.exists():
        local.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(RAW.format(commit=commit, path=path), headers={"User-Agent": "research-check"})
        with urllib.request.urlopen(req, timeout=60) as r:
            local.write_bytes(r.read())
    got = hashlib.sha256(local.read_bytes()).hexdigest()
    want = SHA256.get((version, path))
    if want and got != want:
        raise SystemExit(f"{version}:{path} has sha256 {got}, not {want}: the file changed")
    return local


def ols(x: list[float], y: list[float]) -> tuple[float, float]:
    """Least-squares slope and its standard error (n - 2 degrees of freedom, as in their code)."""
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sxx
    resid = [b - my - slope * (a - mx) for a, b in zip(x, y)]
    se = math.sqrt(sum(r * r for r in resid) / max(n - 2, 1) / sxx)
    return slope, se


def compute_growth(version: str) -> dict:
    rows = [r for r in csv.DictReader(fetch(version, "data/openai_rd_spend_flops.csv").open(encoding="utf-8"))
            if START <= int(float(r["year"])) <= END]
    years = [int(float(r["year"])) for r in rows]
    out = {"years": years}
    for col in rows[0]:
        if col == "year":
            continue
        v = [float(r[col]) for r in rows]
        slope, se = ols(years, [math.log(a) for a in v])
        out[col] = {
            "values": v,
            "ols_slope": slope, "ols_se": se,
            "end_points": math.log(v[-1] / v[0]) / (years[-1] - years[0]),
        }
    return out


def staff_growth(version: str) -> dict:
    t, y = [], []
    path = fetch(version, "data/ai_companies/ai_companies_staff_reports.csv")
    for r in csv.DictReader(path.open(encoding="utf-8")):
        if r["Company"] != "OpenAI" or not r["Date"] or not r["Staff count"]:
            continue
        d = date.fromisoformat(r["Date"][:10])
        n = float(r["Staff count"].replace(",", "").strip())
        if d >= date(START, 1, 1) and n > 0:
            t.append(d.year + (d.timetuple().tm_yday - 1) / 365.25)
            y.append(math.log(n))
    slope, se = ols(t, y)
    return {"points": len(t), "first": min(t), "last": max(t), "ols_slope": slope, "ols_se": se}


def ratio(g_a: float, g_k: float, g_l: float, eps: float) -> float:
    return g_a / (eps * g_k + (1 - eps) * g_l)


def main() -> int:
    code = fetch("pinned", "code/steady_state.py").read_text(encoding="utf-8")
    assert 'np.log(df["total_flops"])' in code and "estimated_total_flops" in code, "their g_K input moved"
    assert "START_YEAR = 2022" in code and "end_year=2025" in code, "their window moved"
    g_a = math.log(3.0)  # their NUMERATOR_MULTIPLIER_POINT = 3.0, so g_A = ln 3
    report = {"published": PUBLISHED, "g_A_their_code": g_a, "versions": {}}
    for version in ("first", "pinned"):
        staff = staff_growth(version)
        comp = compute_growth(version)
        g_k, g_l, eps = comp["estimated_total_flops"]["ols_slope"], staff["ols_slope"], PUBLISHED["eps_K"]
        r_central = ratio(g_a, g_k, g_l, eps)
        report["versions"][version] = {
            "commit": COMMITS[version],
            "compute": comp,
            "g_K_their_method": g_k,
            "g_L_their_method": staff,
            "g_K_over_published": g_k / PUBLISHED["g_K"],
            "lambda_over_beta_their_central": r_central,
            # Appendix D: with Cobb-Douglas inputs the explosion parameter is (1 - eps_K) lambda / beta.
            "appendix_d_parameter_their_central": (1 - eps) * r_central,
            # The compute share above which (1 - eps) lambda / beta < 1, from (1 - e) g_A = e g_K + (1 - e) g_L.
            "share_where_appendix_d_parameter_is_1": (g_a - g_l) / (g_a - g_l + g_k),
            "lambda_over_beta_published_inputs": ratio(PUBLISHED["g_A"], PUBLISHED["g_K"], PUBLISHED["g_L"], eps),
        }
    first = report["versions"]["first"]["compute"]["estimated_total_flops"]["values"]
    pinned = report["versions"]["pinned"]["compute"]["estimated_total_flops"]["values"]
    report["flops_revision_ratio_pinned_over_first"] = dict(zip(map(str, report["versions"]["first"]["compute"]["years"]),
                                                                (b / a for a, b in zip(first, pinned))))
    print(json.dumps(report, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
