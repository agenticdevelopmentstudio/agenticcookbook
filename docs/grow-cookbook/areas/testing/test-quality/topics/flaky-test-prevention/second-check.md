## ignoring-flaky-tests-misses-real-bugs
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- citation 3: holds-quote
- citation 4: holds-quote
- result: confirmed
- note: Each of the four attributed sentences appears verbatim on its own page (Fowler, Micco, Listfield, Lam et al. abstract).

## do-not-simply-disable-flaky-tests
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- citation 3: n/a
- result: confirmed
- note: Luo F.12 and I.12 are verbatim. The pytest sentence sits under "Xfail strict" and refers to `xfail` with strict=False, which matches the claim.

## retry-big-tests-but-fix
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The Android stability page has both sentences and the Key Point verbatim.

## fix-flaky-tests-soon-no-fixed-priority
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: Fowler gives the 8-test and one-week limits only as examples ("e.g.", "such as"). Neither source sets a priority level.

## quarantine-then-fix-quickly
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: Both quotes are verbatim, and Micco describes automatic quarantine plus filing a bug.

## tests-isolated-from-each-other
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- citation 3: holds-quote
- result: confirmed
- note: All three quotes are verbatim (Fowler, SWE at Google ch. 11, .NET best practices).

## clean-shared-state-fixes-order-dependence
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Luo's shared-state description, F.10 (74%) and I.10 are all verbatim in the PDF.

## parallel-runs-expose-shared-state
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: The pytest flaky page and the JUnit parallel-execution page (the @ResourceLock example) hold the quotes verbatim.

## tests-should-not-rely-on-order
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both fragments are verbatim on the JUnit test-execution-order page.

## order-dependency-share
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: The iDFlakies PDF (from WebFetch's saved copy, since direct curl failed) and the Gruber abstract both hold their quotes. The quote does not say "Java", but the same iDFlakies paragraph says "Maven-based Java projects", so the claim's Java label is sourced.

## unit-tests-avoid-infrastructure
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Verbatim on the .NET unit-testing best-practices page.

## small-tests-no-sleep-network-disk
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The full source sentence reads "aren't allowed to sleep, perform I/O operations, or make any other blocking calls". The medium-test localhost limit is verbatim too.

## unit-scope-differs-from-test-size
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: All three fragments are verbatim in SWE at Google ch. 11. The claim's conclusion about where the no-network limit attaches is a fair reading of the size/scope split.

## test-double-for-remote-services
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both fragments (Test Double, Contract Tests) are verbatim in Fowler.

## bazel-block-network
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Verbatim on Bazel's common-definitions page, including the condition that it applies only when sandboxing is enabled.

## luo-other-causes
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: All five category descriptions (Resource Leak, Network, Time, IO, Randomness) are verbatim in the Luo PDF.

## framework-temp-directories
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: JUnit's @TempDir text and pytest's tmp_path text are verbatim.

## never-bare-sleep-for-async
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Verbatim in Fowler, including his "asynchonous" typo.

## avoid-sleep-wait-on-conditions
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: All three fragments are verbatim. Espresso idling resources are named on the same page as the solution.

## espresso-idling-resources-not-sleep
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote covers only Thread.sleep(), but the claim also names retry loops. The page does list "Implementing retry wrappers, which use a loop..." as a second bad workaround, so extending the quote would fix this.
- correction: refuted (quote-found yes, supports-claim partly); trust 78 -> 58; a rule citing it cannot carry MUST

## sleep-fixes-only-lower-the-chance
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Verbatim in the Luo PDF, including the waitFor sentence.

## strict-timing-assertions-flaky
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Verbatim on the pytest flaky page.

## fake-timers-control-time
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- citation 3: holds-quote
- result: confirmed
- note: The Jest, Vitest and Go synctest texts are all verbatim.

## luo-top-three-causes
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: F.1 and the 74/32/19 out of 161 counts are verbatim. The paper studies Apache Software Foundation commits, as the claim says.

## google-flaky-rate-and-causes
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The 1.5% rate, the list of causes and the 16% figure are all verbatim in Micco.

## fowler-common-causes
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both fragments are verbatim in Fowler.

## seed-randomness-reproducibly
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: The Python random docs hold the quote verbatim. PyPI blocks plain curl (a bot-challenge page), so the pytest-randomly fragments were checked through WebFetch, which confirmed "resets Python's global random seed to a fixed value" and "By resetting the random seed to a repeatable number for each test".

## random-order-with-reported-seed
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: The go test -shuffle text is verbatim, and so is JUnit's "orders test methods pseudo-randomly and supports configuration of a custom seed".

## luo-flaky-from-first-version
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: F.2, I.2 and the summary sentence are verbatim in the Luo PDF.

## reruns-needed-for-confidence
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: The Gruber abstract (170 reruns) and the Luo sentence are both verbatim.

## repeat-run-tools
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- citation 3: holds-quote
- citation 4: holds-quote
- result: confirmed
- note: All four are verbatim. In the Bazel manual the flaky status depends on --runs_per_test_detects_flakes being set, which is consistent with "can mark".

## random-order-exposes-dependencies
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- citation 3: holds-quote
- result: confirmed
- note: The pytest and Luo text is verbatim, and WebFetch confirmed pytest-randomly's "risk of surprising inter-test dependencies is reduced". The sources say randomisation "can help"; "the known way" is a little stronger, but it reads as "a known solution", not a modal overstatement.

## run-tests-under-race-detector
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: All three fragments are verbatim in Go's race-detector article.

## retries-are-not-a-fix
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- citation 3: holds-quote
- citation 4: holds-quote
- result: confirmed
- note: All four quotes are verbatim. Bazel's sentence is about the `flaky` attribute, which matches "marking a test flaky".

## flaky-marking-encourages-ignoring
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote supports "reduces false positives but encourages developers to ignore flakiness", but not "delays finding real breakage". Micco's next sentences do say that (a 15-minute flaky-marked test's breakage "will not be discovered until 3 executions ... or 45 minutes"), so extending the quote would fix this.
- correction: refuted (quote-found yes, supports-claim partly); trust 72 -> 52; a rule citing it cannot carry MUST

## larger-tests-flakier
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: The Listfield percentages and the Android scope sentence are both verbatim.

## flakiness-erodes-trust
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- citation 3: holds-quote
- result: confirmed
- note: SWE at Google, Fowler and the Eck et al. abstract each hold their quote verbatim.
