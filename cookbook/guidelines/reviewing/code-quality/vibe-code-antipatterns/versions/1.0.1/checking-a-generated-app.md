
This section is informative: it shows one order and the tools that make the rules practical, not a required method.

1. Read the change first. Note which files an agent touched, how large the change set is, and whether the app is public or holds user data or credentials; those set how closely each family below is reviewed.
2. Run the scanners. A secret scanner (Gitleaks as a pre-commit hook or GitHub Action, TruffleHog to confirm whether a found secret is live, so a live one is revoked at its provider), static analysis (CodeQL, or SonarQube as Sabra et al. used it), a dependency audit (OSV-Scanner or the ecosystem's audit command), and a copy/paste detector (jscpd). Anthropic's `/security-review` command and GitHub's agent scans cover part of this on the branch.
3. Read the client. Search the built bundle and the source for public-prefixed variables, keys and tokens, and for access checks that run only in the browser.
4. Read the backend's rules. List every table, bucket and rules file; confirm RLS or equivalent rules are on and that public access is intended.
5. Read the configuration. Check the production settings for debug flags, error detail, CORS, rate limits, resource limits and security headers.
6. Read the tests. Check each new test for a real assertion against independently known behaviour, and the diff for deleted tests and new mocks.
7. Confirm each new package. Look it up on its registry and its source repository before installing it.

