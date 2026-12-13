"""Assemble paper/analysis/similarity_analysis_1 from the five sim_*.json batches."""
import csv, glob, json, os, re, sys
from collections import Counter

S = os.path.dirname(os.path.abspath(__file__))
REPO = sys.argv[1]
OUT = os.path.join(REPO, "paper", "analysis", "similarity_analysis_1")
os.makedirs(OUT, exist_ok=True)
DATE = "2026-12-13"
TARGET = "Final/DCS_PathIMS_IHC_13.docx (v13, 2026-12-13)"

recs = []
for f in sorted(glob.glob(os.path.join(S, "sim_R*.json"))):
    recs += json.load(open(f))
recs.sort(key=lambda r: r["id"])
assert [r["id"] for r in recs] == [f"R{i:03d}" for i in range(1, 101)], "inventory must be R001-R100"
rmap = json.load(open(os.path.join(S, "r_map.json")))
v13 = json.load(open(os.path.join(S, "v13_refmap.json")))

W = [("problem", "Problem", .20), ("concepts", "Conceptual", .15), ("methodology_score", "Methodological", .20),
     ("dataset", "Experimental", .10), ("findings", "Findings", .15), ("contribution", "Contribution", .20)]
num = lambda v: isinstance(v, (int, float))
f2 = lambda v: f"{v:.2f}" if num(v) else "Not Assessable"


def cat(s):
    if not num(s): return "Unscored"
    return "C1" if s >= .80 else "C2" if s >= .70 else "C3" if s >= .60 else "C4" if s >= .50 else "C5"


# ---- validation of each score -------------------------------------------------
issues = []
for r in recs:
    dims = [r[k] for k, _, _ in W]
    avail = [(r[k], w) for k, _, w in W if num(r[k])]
    r["renormalised"] = False
    if not avail:
        assert not num(r["overall"]); continue
    full = round(sum(v * w for v, w in avail) + 1e-9, 2)
    tw = sum(w for _, w in avail)
    renorm = round(sum(v * w for v, w in avail) / tw + 1e-9, 2)
    if len(avail) == 6:
        if abs(full - r["overall"]) > 0.005: issues.append(f"{r['id']}: stated {r['overall']} vs computed {full}")
    else:
        r["renormalised"] = True
        r["assessed_weight"] = tw
        if abs(renorm - r["overall"]) > 0.005: issues.append(f"{r['id']}: stated {r['overall']} vs renormalised {renorm}")
    for k in ("relevance", "unique_value"):
        assert 0 <= r[k] <= 1
    for v, _ in avail: assert 0 <= v <= 1
assert not issues, issues

# ---- final decision (analysis decision + author-approved override) ---------------
for r in recs:
    r["v13_ref"] = v13[r["id"]]
    r["v12_ref"] = rmap[r["id"]]["v12_ref"]
    r["cat"] = cat(r["overall"])
    r["final"] = r["decision"]
    r["override"] = ""
    if r["v13_ref"] and r["decision"] != "Keep":
        r["final"] = "Keep"
        r["override"] = ("Analysis decision was Conditional; the authors' v13 brief (item B7) adds this paper to §2.1, "
                         "Table 1 and §5.2, so it is cited in v13 and the final decision is Keep.")

scored = [r for r in recs if num(r["overall"])]
n = len(scored)
pct = lambda k, d=n: f"{100 * k / d:.1f}%"
sp = lambda r: f"{r['overall']:.2f}" if num(r["overall"]) else "NA"
DOI = lambda r: f"[{r['doi']}](https://doi.org/{r['doi']})" if r.get("doi") else (r.get("url") or "—")
cell = lambda s: str(s).replace("|", "/").replace("\n", " ")

# ---- counts ------------------------------------------------------------------------
cum = [(f"Similarity ≥ {t:.2f}", sum(r["overall"] >= t for r in scored)) for t in (.5, .6, .7, .8, 1.0)]
below = [(f"Similarity < {t:.2f}", sum(r["overall"] < t for r in scored)) for t in (.8, .7, .6, .5)]
excl = Counter(r["cat"] for r in scored)
exact1 = sum(r["overall"] == 1.0 for r in scored)
assert sum(excl[c] for c in ("C1", "C2", "C3", "C4", "C5")) == n
for (lab, a), t in zip(cum[:4], (.5, .6, .7, .8)):
    b = n - a; assert dict(below)[f"Similarity < {t:.2f}"] == b
dec_a = Counter(r["decision"] for r in recs)
dec_f = Counter(r["final"] for r in recs)
assert sum(dec_a.values()) == sum(dec_f.values()) == 100
acc = Counter(r["access"] for r in recs)
prov = [r for r in recs if r["provisional"]]
renorm = [r for r in recs if r["renormalised"]]
cited13 = [r for r in recs if r["v13_ref"]]
cited12 = [r for r in recs if r["v12_ref"]]
# sensitivity: drop renormalised scores
strict = [r for r in scored if not r["renormalised"]]
cum_strict = [sum(r["overall"] >= t for r in strict) for t in (.5, .6, .7, .8)]

# ---- master inventory ------------------------------------------------------------------
L = [f"# Master inventory — similarity analysis 1\n",
     f"Comparison target: {TARGET}. Analysis date: {DATE}.\n",
     "Every expected reference (R001–R100) is listed. Source files are the Markdown extractions in "
     "`documents/reference_sources_1/` (read-only). The bibliographic list is `DOC/100_REFERENCES.md` (same order as the R-ids). "
     "\"v12 ref\" and \"v13 ref\" are the paper's reference numbers in those manuscript versions (— = not cited).\n",
     f"Access status: {acc['Full text']} full text, {acc['Abstract only']} abstract only, {acc['Metadata only']} metadata only.\n",
     "| Paper ID | Title | Year | DOI / URL | Source file | Access status | v12 ref | v13 ref |",
     "|---|---|---|---|---|---|---|---|"]
for r in recs:
    L.append(f"| {r['id']} | {cell(r['title'])} | {r['year']} | {DOI(r)} | `documents/reference_sources_1/{r['id']}.md` | "
             f"{r['access']} | {r['v12_ref'] or '—'} | {r['v13_ref'] or '—'} |")
open(os.path.join(OUT, "master_inventory_1.md"), "w").write("\n".join(L) + "\n")

# ---- master comparison -------------------------------------------------------------------------
L = [f"# Master comparison — similarity analysis 1\n",
     f"Comparison target: {TARGET}. One section per reference, R001–R100. Scores are analytical estimates (see `methodology_1.md`); "
     "they do not measure text overlap or plagiarism.\n",
     "## Summary table\n",
     "| Paper ID | Problem | Conceptual | Methodological | Experimental | Findings | Contribution | Overall | Relevance | Unique value | Category | Decision |",
     "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for r in recs:
    L.append(f"| {r['id']} | " + " | ".join(f2(r[k]) for k, _, _ in W) +
             f" | {sp(r)}{'*' if r['provisional'] else ''} | {r['relevance']:.2f} | {r['unique_value']:.2f} | {r['cat']} | {r['final']} |")
L.append("\n\\* provisional score (abstract-only or metadata-only access, or at least one dimension Not Assessable).\n")
L.append("## Detailed comparison\n")
for r in recs:
    L += [f"### {r['id']} · {cell(r['title'])} ({r['year']})\n",
          f"- **Source:** {DOI(r)} · access: {r['access']} · v13 ref: {r['v13_ref'] or 'not cited'}",
          f"- **Research objective:** {r['objective']}",
          f"- **Methodology:** {r['methodology']}",
          f"- **Key findings:** {r['key_findings']}",
          "- **Dimension scores:** " + "; ".join(f"{lab} {f2(r[k])}" for k, lab, _ in W),
          f"- **Overall similarity:** {sp(r)}" + (" (provisional)" if r["provisional"] else "") +
          (f" — weights renormalised over the {r['assessed_weight']:.2f} of weight that could be assessed" if r["renormalised"] else ""),
          f"- **Research relevance:** {r['relevance']:.2f} · **Unique research value:** {r['unique_value']:.2f}",
          f"- **Key similarities:** {r['similarities']}",
          f"- **Key differences:** {r['differences']}",
          f"- **Unique contribution:** {r['unique_contribution']}",
          f"- **Overlaps with:** {', '.join(r['redundant_with']) if r['redundant_with'] else '—'}",
          f"- **Overlap category:** {r['cat']} · **Recommended decision:** {r['final']}" +
          (f" (analysis: {r['decision']})" if r["override"] else ""),
          f"- **Decision rationale:** {r['rationale']}" + (f" {r['override']}" if r["override"] else ""),
          f"- **Suggested manuscript section:** {r['suggested_manuscript_section']}",
          f"- **Evidence / limitations:** {r['evidence']} — {r['limitations']}\n"]
open(os.path.join(OUT, "master_comparison_1.md"), "w").write("\n".join(L))

# ---- CSV ----------------------------------------------------------------------------------
cols = ["paper_id", "title", "year", "doi", "access_status", "v12_ref", "v13_ref", "problem_similarity", "conceptual_similarity",
        "methodological_similarity", "experimental_similarity", "findings_similarity", "contribution_similarity",
        "overall_similarity", "provisional", "weights_renormalised", "research_relevance", "unique_research_value",
        "overlap_category", "analysis_decision", "final_decision", "redundant_with", "limitations"]
with open(os.path.join(OUT, "similarity_scores_1.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(cols)
    for r in recs:
        w.writerow([r["id"], r["title"], r["year"], r.get("doi") or "", r["access"], r["v12_ref"] or "", r["v13_ref"] or ""] +
                   [f"{r[k]:.2f}" if num(r[k]) else "NA" for k, _, _ in W] +
                   [sp(r), str(r["provisional"]).lower(), str(r["renormalised"]).lower(), f"{r['relevance']:.2f}",
                    f"{r['unique_value']:.2f}", r["cat"], r["decision"], r["final"], ";".join(r["redundant_with"]),
                    r["limitations"]])
# re-read check
rows = list(csv.DictReader(open(os.path.join(OUT, "similarity_scores_1.csv"))))
assert len(rows) == 100 and len({x["paper_id"] for x in rows}) == 100

# ---- threshold summary -----------------------------------------------------------------------
L = [f"# Threshold summary — similarity analysis 1\n",
     f"Comparison target: {TARGET}. Calculated by `gen_analysis.py` from the scored records.\n",
     f"- References in inventory: **100**",
     f"- References with a valid overall similarity score: **{n}** (R060 has metadata only and could not be scored)",
     f"- Percentages below use {n} as the denominator.\n",
     "## Cumulative thresholds\n",
     "These counts **overlap** (a paper at 0.72 is counted in ≥ 0.50, ≥ 0.60 and ≥ 0.70). Do not add them together.\n",
     "| Threshold (cumulative) | Number of papers | Percentage of assessed papers |", "|---|---:|---:|"]
L += [f"| {lab} | {k} | {pct(k)} |" for lab, k in cum + below]
L += [f"\nPapers scored exactly 1.00: **{exact1}**.\n",
      "## Exclusive categories\n",
      "Each paper is in exactly one category. These counts add up to the number of scored papers.\n",
      "| Category (exclusive) | Score range | Number of papers | Percentage |", "|---|---|---:|---:|"]
for c, rng in (("C1 — Near-complete overlap", "0.80–1.00"), ("C2 — High overlap", "0.70–0.79"),
               ("C3 — Moderate-to-high overlap", "0.60–0.69"), ("C4 — Moderate overlap", "0.50–0.59"),
               ("C5 — Low overlap", "0.00–0.49")):
    k = excl[c[:2]]; L.append(f"| {c} | {rng} | {k} | {pct(k)} |")
L.append(f"| **Total** | | **{n}** | **100.0%** |")
L += ["\n## Decisions\n", "| Decision | Analysis decision | Final decision (after author-approved v13 citations) | Final % of 100 |",
      "|---|---:|---:|---:|"]
for d in ("Keep", "Conditional", "Exclude"):
    L.append(f"| {d} | {dec_a[d]} | {dec_f[d]} | {dec_f[d]}% |")
L.append(f"| **Total** | **{sum(dec_a.values())}** | **{sum(dec_f.values())}** | **100%** |")
L += ["\n## Reconciliation checks (all passed)\n",
      f"1. Inventory has 100 unique IDs, R001–R100, and the CSV has 100 rows.",
      f"2. Exclusive categories sum to {n} = number of scored papers.",
      f"3. For each threshold t, count(≥ t) + count(< t) = {n}.",
      f"4. For every paper with six assessable dimensions, the stated overall score equals Σ(score × weight) rounded to 2 dp.",
      f"5. For the {len(renorm)} papers with a Not Assessable dimension ({', '.join(r['id'] for r in renorm)}), the stated score equals the weighted mean over the assessable dimensions; these are flagged as provisional.",
      f"6. Keep + Conditional + Exclude = 100 (analysis and final).",
      f"7. All {len(cited13)} corpus papers cited in v13 have final decision Keep.",
      "\n## Sensitivity check\n",
      f"Leaving out the {len(renorm)} renormalised scores ({len(strict)} papers) gives cumulative counts ≥ 0.50: {cum_strict[0]}, "
      f"≥ 0.60: {cum_strict[1]}, ≥ 0.70: {cum_strict[2]}, ≥ 0.80: {cum_strict[3]}. "
      f"R022 (0.57, renormalised) is the only one of them at or above 0.50, so the ≥ 0.50 count drops by one; no other threshold changes.\n"]
open(os.path.join(OUT, "threshold_summary_1.md"), "w").write("\n".join(L))

# ---- category lists ----------------------------------------------------------------------------------
def by_cat(c): return sorted([r for r in scored if r["cat"] == c], key=lambda r: -r["overall"])
L = [f"# Category lists — similarity analysis 1\n", f"Comparison target: {TARGET}. Lists A–E are exclusive score ranges and together cover all {n} scored papers. "
     "Lists F–H are cross-cutting views.\n"]
for title, c, note in (("List A — Near-complete overlap (0.80–1.00)", "C1", "Benchmark or redundant?"),
                       ("List B — High overlap (0.70–0.79)", "C2", "Value of the differences"),
                       ("List C — Moderate-to-high overlap (0.60–0.69)", "C3", "What it adds"),
                       ("List D — Moderate overlap (0.50–0.59)", "C4", "What it adds")):
    items = by_cat(c)
    L.append(f"## {title}\n")
    if not items:
        L.append("No papers in this range. No paper scored exactly 1.00.\n"); continue
    for i, r in enumerate(items, 1):
        L.append(f"{i}. **{r['id']}** — {r['title']} — **{r['overall']:.2f}**. Overlap: {r['similarities']} "
                 f"Differences: {r['differences']} {note}: {r['unique_contribution']} Decision: **{r['final']}**.")
    L.append("")
items = by_cat("C5")
L += [f"## List E — Low overlap (0.00–0.49): all {len(items)} papers\n",
      "Being in this list does not make a paper unimportant: most guideline, clinical-context and platform references are here by design.\n"]
for i, r in enumerate(items, 1):
    L.append(f"{i}. **{r['id']}** — {r['title']}\n   - Similarity: **{r['overall']:.2f}**{' (provisional)' if r['provisional'] else ''}\n"
             f"   - Why overlap is limited: {r['differences']}\n   - Relevance: {r['relevance']:.2f} · Unique value: {r['unique_value']:.2f} — {r['unique_contribution']}\n"
             f"   - Recommendation: **{r['final']}** — {r['rationale']}")
L.append("")
top_rel = sorted(recs, key=lambda r: (-r["relevance"], r["id"]))[:15]
L += ["## List F — Highest research relevance (top 15, any similarity)\n"]
L += [f"{i}. **{r['id']}** — {r['title']} — relevance {r['relevance']:.2f}, similarity {sp(r)}, {r['final']}" for i, r in enumerate(top_rel, 1)]
red = sorted([r for r in recs if r["redundant_with"] and r["unique_value"] <= .35], key=lambda r: (r["unique_value"], r["id"]))
L += ["\n## List G — Most likely redundant references\n",
      "Criteria: unique research value ≤ 0.35 and named overlap with at least one other corpus paper.\n"]
L += [f"{i}. **{r['id']}** — {r['title']} — unique value {r['unique_value']:.2f}, similarity {sp(r)}; overlaps {', '.join(r['redundant_with'])}; {r['final']}"
      for i, r in enumerate(red, 1)]
lim = [r for r in recs if r["access"] != "Full text" or r["renormalised"] or not num(r["overall"])]
L += ["\n## List H — Unavailable or insufficiently assessed\n", "See `inaccessible_and_unverified_1.md` for details.\n"]
L += [f"{i}. **{r['id']}** — {r['title']} — {r['access']}; score {sp(r)}{' (renormalised)' if r['renormalised'] else ''}"
      for i, r in enumerate(lim, 1)]
open(os.path.join(OUT, "category_lists_1.md"), "w").write("\n".join(L) + "\n")
assert sum(len(by_cat(c)) for c in ("C1", "C2", "C3", "C4", "C5")) == n

# ---- keep / conditional / exclude ---------------------------------------------------------------------------
L = [f"# Keep, conditional and exclude decisions — similarity analysis 1\n",
     f"Comparison target: {TARGET}.\n",
     "Decisions use relevance and unique value as well as similarity; no single similarity cut-off was used.\n",
     "- **Keep:** cited in the manuscript and supports a claim, or relevant (≥ 0.55) with distinct evidence, method, dataset or benchmark.",
     "- **Conditional:** useful only if the manuscript adds a specific discussion point, or the full text still needs checking. The condition is stated.",
     "- **Exclude:** not cited and either off-scope, or its point is already carried by a stronger corpus paper.\n",
     f"Final counts: Keep **{dec_f['Keep']}**, Conditional **{dec_f['Conditional']}**, Exclude **{dec_f['Exclude']}** (total 100).\n"]
for d in ("Keep", "Conditional", "Exclude"):
    rs = [r for r in recs if r["final"] == d]
    L += [f"## {d} ({len(rs)})\n", "| # | Paper ID | Title | Sim. | Rel. | Unique | v13 ref | Rationale |", "|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rs, 1):
        L.append(f"| {i} | {r['id']} | {cell(r['title'])} | {sp(r)} | {r['relevance']:.2f} | {r['unique_value']:.2f} | {r['v13_ref'] or '—'} | "
                 f"{cell(r['rationale'])}{(' ' + r['override']) if r['override'] else ''} |")
    L.append("")
open(os.path.join(OUT, "keep_conditional_exclude_1.md"), "w").write("\n".join(L))

# ---- retained shortlist -------------------------------------------------------------------------------------
INTENT = [("guideline", "Background / reporting standard"), ("Guideline", "Background / reporting standard"),
          ("Allred", "Benchmark / comparison"), ("dataset", "Dataset / comparison"), ("normalis", "Methodology"),
          ("foundation", "Comparison / future work"), ("platform", "Platform comparison"), ("YOLO", "Methodology"),
          ("HER2", "Evidence / comparison")]
def intent(r):
    t = r["title"] + " " + r["unique_contribution"]
    for k, v in INTENT:
        if k in t: return v
    return "Evidence"
keep = sorted([r for r in recs if r["final"] == "Keep"],
              key=lambda r: (-(0.4 * r["relevance"] + 0.35 * r["unique_value"] + 0.25 * (r["overall"] if num(r["overall"]) else 0)), r["id"]))
L = [f"# Retained-papers shortlist — similarity analysis 1\n", f"Comparison target: {TARGET}.\n",
     f"**{len(keep)} of 100** references are recommended for retention ({len(cited13)} are already cited in v13). "
     f"{dec_f['Conditional']} are conditional and {dec_f['Exclude']} are recommended for exclusion; see `keep_conditional_exclude_1.md`.\n",
     "Retention priority = 0.40 × relevance + 0.35 × unique value + 0.25 × similarity. It orders the list only; every listed paper is a Keep.\n",
     "| Final rank | Paper ID | Title | Sim. | Rel. | Unique | Main contribution | Intended use | Manuscript section | v13 ref | Justification |",
     "|---|---|---|---|---|---|---|---|---|---|---|"]
for i, r in enumerate(keep, 1):
    L.append(f"| {i} | {r['id']} | {cell(r['title'])} | {sp(r)} | {r['relevance']:.2f} | {r['unique_value']:.2f} | {cell(r['unique_contribution'])} | "
             f"{intent(r)} | {cell(r['suggested_manuscript_section'])} | {r['v13_ref'] or 'not cited — consider citing'} | {cell(r['rationale'])} |")
open(os.path.join(OUT, "retained_papers_1.md"), "w").write("\n".join(L) + "\n")

# ---- inaccessible --------------------------------------------------------------------------------------------
L = [f"# Inaccessible and unverified — similarity analysis 1\n", f"Comparison target: {TARGET}.\n",
     f"- Full text: {acc['Full text']} · Abstract only: {acc['Abstract only']} · Metadata only: {acc['Metadata only']}",
     f"- Provisional scores: {len(prov)}",
     f"- Scores computed over fewer than six dimensions (weights renormalised and flagged): {len(renorm)}",
     "- Broken URLs: not re-checked in this run. Each source file was built from its DOI record; R060 has metadata only, so its content could not be checked.",
     "- Duplicates: no duplicate DOIs or titles among R001–R100 (checked by script).\n",
     "Access was downgraded during the comparison for R009, R086 and R095 (the Markdown file held the abstract only), so these counts differ from `r_map` (79 / 20 / 1).\n",
     "| Paper ID | Title | Access | Overall | Not-assessable dimensions | Limitation | Decision |", "|---|---|---|---|---|---|---|"]
for r in lim:
    na = ", ".join(lab for k, lab, _ in W if not num(r[k])) or "—"
    L.append(f"| {r['id']} | {cell(r['title'])} | {r['access']} | {sp(r)} | {na} | {cell(r['limitations'])} | {r['final']} |")
open(os.path.join(OUT, "inaccessible_and_unverified_1.md"), "w").write("\n".join(L) + "\n")
dois = [r["doi"].lower() for r in recs if r.get("doi")]
assert len(dois) == len(set(dois)); assert len({r["title"].lower() for r in recs}) == 100

json.dump(dict(n=n, cum=cum, below=below, excl=dict(excl), exact1=exact1, dec_a=dict(dec_a), dec_f=dict(dec_f), acc=dict(acc),
               prov=len(prov), renorm=[r["id"] for r in renorm], cited13=len(cited13), cited12=len(cited12),
               cum_strict=cum_strict, keep_top=[r["id"] for r in keep[:20]], red=[r["id"] for r in red],
               c5=len(by_cat("C5"))), open(os.path.join(S, "analysis_stats.json"), "w"), indent=1)
print("ok", n, dict(excl), dict(dec_f), len(keep), len(red), len(lim))
