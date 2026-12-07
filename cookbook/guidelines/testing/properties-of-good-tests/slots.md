
- `test-speed-budget`: the longest a single test of each size the team runs may take, which `should-be-fast` holds each test to; the team states it as a time per test for each size it names, such as milliseconds for a unit test, as Microsoft's .NET guidance puts it, up to a size's whole timeout, which Bazel sets by default at 60 seconds for a small test, 300 for a medium one and 900 for a large one.

