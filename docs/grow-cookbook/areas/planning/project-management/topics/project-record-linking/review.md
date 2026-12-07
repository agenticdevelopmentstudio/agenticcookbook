# Review: project-record-linking

## Findings

none

## Checked

- The scope of this round: diff-3.md changes only two framing lines in `references.md`, the section's intro and the lead-in to the second list. No rule, slot, how-to, rationale or frontmatter text changed.
- The new intro's claim that each entry in the second list "holds at least one address this research does not cite" is true. A script compared every URL in the second list with research.json `sources` (36 URLs). Every entry holds at least one URL that is not in `sources`. For PRINCE2, `issue-register` has no trailing slash. For GitHub Docs, the REST page is not in `sources`.
- The new intro's claim that "Two of them also hold an address this research cites, which is in the first list as well" is exact. Only the PRINCE2 Wiki *Risk register* URL and the GitHub Docs *Creating issue dependencies* URL from the second list are in `sources`. Both also appear in the first list. No other entry in the second list holds a cited URL.
- The new lead-in ("The earlier text's entries, kept word for word; each holds at least one address this research does not cite:") is true. It no longer says the entries were cited by the earlier research only.
- The base reference entries in the second list are unchanged in this round. The diff touches only the two framing lines, so the lossless check is not affected.
- The first list still equals research.json `sources` exactly, with none missing and none extra (checked by script).
- `cookr roles check` is ok: 18 rules, no findings, four skills compile. `cookr validate --research` on the folder passes.

## Rulings

- R2.1: fixed — the lead-in no longer says "cited by the earlier research only". It now says the entries are kept word for word and that each one holds an address this research does not cite. The intro names the risk-register page and *Creating issue dependencies* as also cited and in the first list. Both statements match research.json `sources` (checked by script).

## Lint

/lint-artifact on `cookbook/guidelines/planning/project-management/project-record-linking` (type guideline, against `cookbook/guidelines/cookbook/authoring/guideline-formatting/rules.md`):

- Shared checks: FM-01 to FM-13, including FM-11a, all PASS.
- Guideline checks: GF-01, GF-02 and GF-03 PASS, along with roled parts, rule names, slots (`dangling-link-severity` is declared and used by `check-links-for-dangling-targets`, and the alias is recorded), and conformance and scope.
- WARN GF-04: there is no `## Compliance` section. The rules, review-bar and build-bar parts serve that purpose.
- Repo-wide, `cookr validate` reports `unknown-claim` under `guidelines/cookbook/...`. None of it concerns this artifact.
- Summary: Pass 18, Warn 1, Fail 0. RESULT: CLEAN.

lint: clean

verdict: pass
