
| Check | Status | Category |
|-------|--------|----------|
| must-default-to-the-safest-option ([adc.principle.explicit-over-implicit](cookbook:e114c41c-d203-454c-bc7c-cc128f6ebadd)) | partial | User Safety |
| should-collect-only-what-is-needed ([adc.guideline.implementing.security.privacy](cookbook:29057cf0-a38b-4c35-8b8b-52e12bf54784)) | partial | Privacy |
| must-not-log-pii ([adc.guideline.implementing.security.sensitive-data](cookbook:22f1ca04-2d1d-4faf-8bf0-c6abcd60802c)) | partial | Security |
| should-make-operations-safe-to-repeat ([adc.principle.idempotency](cookbook:39c2d053-006f-42c9-9db4-d991c1688024)) | partial | Reliability |
| should-fail-gracefully-in-production-loudly-in-debug ([adc.principle.fail-fast](cookbook:425271ea-92b6-4df6-9a83-94795f1be377)) | partial | Reliability |

> Status is `partial`: this recipe specifies the integration-level requirements that satisfy these checks, but compliance is verified per concrete pipeline run, not at the recipe level.

