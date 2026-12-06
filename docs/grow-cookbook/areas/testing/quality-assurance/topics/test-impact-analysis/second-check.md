## develocity-records-selection-reason
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The Develocity PTS page has the sentence word for word ("The Build Scan® indicates which tests were selected and which weren't along with the reason why.").

## nx-explain-why-affected
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page also says "Pass `--explain=stdout` for the data as JSON, or `--explain=reasons.json` to write it to a file", which supports the JSON part of the claim. It adds that --explain needs targets passed with -t and exits without running the tasks.

## target-determinator-verbose-explains
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: This is the README's help text for the -verbose flag, word for word.

## azure-tia-reports-selection
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The page also says "TIA is integrated into existing test reporting at both the summary and details levels, including notification emails." The quote is listed as one way "to evaluate whether TIA is selecting the appropriate tests", so it is an option, not a requirement.

## azure-tia-unknown-file-type-runs-all
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Word for word under "Manage Test Impact Analysis behavior". The page also lists "Safe fallback" (HTML/CSS changes cause all tests to run).

## bazel-diff-changed-list-correctness-contract
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence (with "superset" in bold) is in the README's Query Service `POST /impacted_targets` section, about the optional `modifiedFilepaths` array. It applies to that API's input only.

## hammant-resource-files-unmapped
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence describes Google's Testar (2006) and comes from the account of its author, Mikhail Dmitriev, which Hammant's article reports. The limit applies when test outcomes depend on external input such as resource files, and the article adds that "the user needs to explicitly specify all these files to Testar."

## bazel-diff-fallback-logged
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is in the Partial Graph Updates section (`--baseHashes`/`--partialGraph`). The fallback described there is from deriving hashes off a base file to a full hash generation, which then feeds impacted-target computation. Triggers include files that are added, deleted or renamed, and changes to BUILD, Starlark or bazelrc files.

## aws-tia-examines-code-differences
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Word for word in AWS DevOps Guidance QA.FT.4. The practice as a whole is in the category "OPTIONAL".

## mill-folder-based-selection-not-enough
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote matches (the page's sentence goes on with a colon and examples). The "only after merging" part of the claim comes from the next lines: "Only after merging, you notice other folders' tests failing". The same post says folder-based selection "works fine for codebases with 10-100 developers".

## bazel-diff-content-hashes
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is in the FAQ "What does the SHA256 value of generate-hashes represent?" (`source_file` is escaped in the markdown), grammar error included.

## azure-tia-robust-selection
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Word for word ("**A robust test selection mechanism**. It includes existing impacted tests, previously failing tests, and newly added tests."). The page does not say how far back "previously" reaches.

## develocity-pts-always-chooses
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Word for word. The page never defines "recently"; its 14-day figures are about thresholds for too little data, not about what "recently" means.

## meta-retrain-weekly
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: In Section IV.D "Deployment Process" of the arXiv PDF, word for word. The list after it reads: train a new model with freshly collected data; check it against predefined criteria (e.g. SelectionRate < 0.3 at TestRecall = 0.9); notify the team if the check fails; the passing model "automatically replaces one operating in production."

## meta-blog-retrain-regularly
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The tool would not return the whole sentence in one quote because of its length. It gave the first half word for word and the rest ("using test results from recently submitted code changes") in a paraphrase that matches. The sentence before it says the selection strategy must adapt because the codebase keeps changing.

## develocity-model-updated-each-scan
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Word for word on the Develocity PTS page.

## launchable-model-inputs
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is on the page, and so is the input list: test execution history, test characteristics, the historical correlation between changed files and failed tests, test and file name/path similarity, and change characteristics. The page also lists "Flavors", which the claim leaves out.

## hammant-update-the-map
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Word for word, about the coverage-based map linking production source files to tests. The article does not say "stale"; that reason is implied by the need to keep updating the map, not stated.

## aws-optimize-before-predictive-selection
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Word for word, including the source's stray period after "(ML)". The wording is "should" (SHOULD strength), and the practice's category is OPTIONAL.

## aws-no-predictive-exclusion-of-security-tests
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Word for word, as the last of the "additional controls" AWS recommends if you choose predictive test selection. "We do not recommend" is SHOULD NOT strength.
