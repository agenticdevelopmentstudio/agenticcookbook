
- `must-use-problem-details`: an error body in an ad-hoc shape, or one sent as `application/json` instead of `application/problem+json`.
- `must-include-type`: a problem response with no `type` URI.
- `must-keep-title-stable`: a `title` built from the occurrence (ids, counts, field names) so it changes between occurrences of the same error.
- `must-mirror-status`: a `status` field that differs from the HTTP status code of the response.
- `may-add-extension-fields`: occurrence data (such as per-field errors or a trace id) packed into `detail` or `title` instead of extension fields.
- `may-add-extension-fields`: surface `errors[]` field for field-level validation;
- `must-not-show-raw-status-codes`: a raw HTTP status code shown to the user.
- `must-handle-documented-error-codes`: a documented error code that no client code path handles
