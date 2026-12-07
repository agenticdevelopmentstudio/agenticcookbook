
This section is informative: it shows one way to keep the rules, not a required method.

1. Isolation. Each unit test builds its own fixture from scratch rather than reading one another test left behind, and touches no global variable another test changes. A runner that runs tests in parallel by default, as Swift Testing does, makes shared state show up as unreliable outcomes.
2. Determinism. A clock and a random number generator are parameters of the code under test, which its unit tests set; the rules for doing so are [adc.guideline.testing.flaky-test-prevention](cookbook:05d00147-5c49-42d8-bdbd-cf8fd7dc2379)'s `should-not-rely-on-system-clock` and `seed-random-values-reproducibly`. A test that fails only when run in parallel can point to a reliance on test order, and lack of isolation is a common cause of a result that varies.
3. Readability and specificity. A test's body holds all it needs to be understood, its name says what it tests, and its failure message says what was wrong, with what inputs, what was got and what was expected. One Act per test makes it plain which action failed.
4. Behaviour and structure. A test goes through the public API, so a change that breaks the test could also break a user, and a private method is tested through the public method that calls it. It checks the state the code leaves, not the calls the code made, and keeps mocks, strict mocks above all, to the boundaries where they are needed.
5. Predictiveness. A suite is gauged by how many seeded faults it kills, as mutation testing measures, rather than by its coverage figure, and predictiveness comes from the mix of small and large tests, not from each unit test.
6. Runner options. The checks a build can run use each runner's own options:

| Runner | Shuffle | Seed | Subset | Repeat |
|---|---|---|---|---|
| Go | `go test -shuffle` | none named | `go test -run` | `go test -count` |
| Jest | `--randomize` | a seed | `--testNamePattern` | none named |
| Vitest | `sequence.shuffle` | none named | none named | none named |
| JUnit | random method and class orderers | the orderer's configured seed | none named | none named |
| pytest | pytest-randomly and similar plugins | none named | none named | none named |
| Xcode | none named | none named | none named | repeated test runs |

