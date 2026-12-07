# Integrate: project-record-linking

Review round 4 passed with no findings (`review-4.md`), and `review_findings.py status` gave `next: integrate`.

## Step 1: lossless

`cookr roles lossless cookbook/guidelines/planning/project-management/project-record-linking --base f7736c6943a7d03f4426f4cf02638d12b705ddf8` exits 0:

- verbatim 3, reworded-judged 31;
- reworded-unjudged, judged-fail and stale are all 0;
- checked 142, missing 0, failures 0.

The lossless failure after round 3 (`lossless-3.md`) was three word-check entries. Round 4 resolves them by quoting the three base rules word for word in the rationale.

## Step 2: validate

**This artifact passes:**
- `cookr validate --research cookbook/guidelines/planning/project-management/project-record-linking` prints "Research passed." and exits 0.
- `cookr roles check` on the folder reports ok, 18 rules and 0 findings.
- The `--research` and `roles check` runs are folder-scoped and stand in for a validate of this artifact alone, because `cookr validate` cannot be run on one folder.

**The whole-cookbook `cookr validate` exits 1, but every finding is outside planning/project-management.**
- It prints "All 401 artifacts passed deterministic checks".
- Links, index drift, compile and neutrality all pass.
- Its Research section has no finding in planning/project-management. The findings are:

| Artifact | Findings |
|---|---|
| `guidelines/cookbook/authoring/activity-triggers` | 97 unknown-claim, 7 prior-rule-kept, 2 undeclared-slot |
| `guidelines/implementing/feature-management/feature-flags` | 4 prior-rule-kept |
| `guidelines/implementing/feature-management/debug-mode` | 1 prior-rule-kept |

`/repair-cookbook --dry-run` found nothing it can repair automatically, and it reported these research findings as needing their topics re-run. The orchestrator cleared integration on 2026-12-06 because the failures are outside this area.

**Team return:** `team_return.py` was re-run for the area. It returns no rule.

## Step 3: bump

`cookr bump` moved the version from 1.0.1 to 2.0.0. It set `modified` to 2026-12-06, added a Change History row and kept the 1.0.1 snapshot under `versions/1.0.1/`.

## Step 4: add-artifact

`/add-artifact` results:
- **Lint:** phase A passed for all 401 artifacts.
- **Approval:** the stamp now reads `approve-artifact v2.0.0`, dated 2026-12-06.
- **Index:** `cookr update` made no changes, and the index already lists the artifact.
- **Counts:** they match with no edits (296 guidelines; planning 42).

## For the owner

`cookr validate` gave no `owner-decides` warning on this topic.

Lint's phase B quality pass raised advisory notes, which lint-artifact does not count as failures. They are recorded here for a later revision:
- **Example breaks a rule:** the realised-risk example's "see I-01" and "came from R-7" do not keep `typed-links-with-both-readings`.
- **Build bar is too absolute:** it words SHOULD rules as absolutes, which leaves no room for a stated departure.
- **Rule names say more than the rules:** this applies to `id-never-reused-or-renamed` and `duplicate-closed-with-link-to-original`.
- **Questioned citation:** `record-links-to-the-finding-that-raised-it` cites `pg-prince2-unique-ids`, which lint questions.
- **Undefined word:** the intro's "binds" is not defined.
- **No triggers:** `triggers` is empty.
- **References out of sync:** the References body lists URLs that the `references` field lacks.
- **Bar wording drift:** the build bar's wording of record-links-to-the-finding differs from the rule, and two review-bar bullets overlap.
- **Long quotes in the rationale:** the word-for-word earlier text that the lossless check requires is long, and the lead-in paragraph appears three times.

integrated: 2026-12-06
