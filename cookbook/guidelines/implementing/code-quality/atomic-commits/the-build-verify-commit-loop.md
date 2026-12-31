
For every logical change:

1. **Make the change** — implement one coherent unit of work
2. **Build** — run the platform build command (`xcodebuild`, `./gradlew build`, `npm run build`, `dotnet build`, `cargo build`)
3. **Verify** — the build MUST pass and existing tests MUST still pass before committing, except for a commit that saves a session's unfinished work on the session's own branch as the session is about to end (`must-pass-build-and-tests-before-commit`)
4. **Commit** — commit the passing change with a descriptive message
5. **Repeat** — move to the next logical change
