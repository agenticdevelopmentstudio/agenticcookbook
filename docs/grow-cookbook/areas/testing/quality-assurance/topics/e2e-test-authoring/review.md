# Review: e2e-test-authoring

## Findings

none

## Checked

- diff-3.md: the only change this round is `writing-a-spec.md` step 7, the `playwright/.auth` sentence; no other text changed, so nothing else is re-reviewed.
- `writing-a-spec.md` step 7 now reads "Playwright recommends creating a `playwright/.auth` directory for stored authentication state and adding it to `.gitignore`". That matches claim `ks-pw-auth-dir-gitignore` ("We recommend to create playwright/.auth directory and add it to your .gitignore.") at its strength: a recommendation the user carries out, not Playwright's own behaviour.
- The rule behind that step, `e2e-sensitive-files-git-ignored` in `rules.md`, is unchanged at SHOULD. It still cites `ks-pw-auth-dir-gitignore` and `ks-pw-auth-state-sensitive`, and both exist in research.json.
- No other statement in the changed line claims tool behaviour that its claims record only as advice, so the class R2.1 named has no other instance.
- disputes.md is absent: the author disputed nothing.

## Rulings

- R2.1: fixed — step 7 now uses the requested wording, "Playwright recommends creating a `playwright/.auth` directory for stored authentication state and adding it to `.gitignore`", which matches claim `ks-pw-auth-dir-gitignore`.

## Lint

cookr lint (run in the foreground with the prescribed cookr invocation, against the guideline's absolute path; exit 0):

- Phase A (deterministic checks): all 401 artifacts passed. No errors.
- Phase B (LLM quality pass): advisory notes only, none of them a lint error, and none on text changed this round:
  - Principle violations:
    - `suppress-unsupported-confidence` on rules that cite partly refuted claims (`rationale-cites-assertion-source`, `e2e-ci-artifacts-treated-as-sensitive`, `e2e-multiple-assertions-per-test`, `e2e-locators-user-facing-first`).
    - `cite-the-claim-not-the-document` on `e2e-live-environment-held-stable`.
    - `dry` on the waiting rules.
    - `srp` on the three secrets-management rules.
    - `principle-of-least-astonishment` on the `android` and `windows` platforms.
  - Convention drift:
    - the `android` platforms value
    - the isolation/determinism strength split, written up only as prose
    - three rule names without the `e2e-` prefix
    - duplicate Change History rows (left to stage 5)
    - status `draft` despite an approval stamp
  - Recipe quality:
    - build bars stricter than their rules (`e2e-set-up-state-programmatically`, `e2e-fix-flaky-tests`)
    - the vacuous MAY rule `e2e-multiple-assertions-per-test`
    - a `pull_request_target` security gap
    - a long scope paragraph

lint: clean

verdict: pass
