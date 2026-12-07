
# Decision Records

Record each significant decision once, in a short record that states its context, the decision, why it was made, the options that lost, who decided, when, its status and all its consequences, and keep the record where everyone it affects can find it. A later decision that changes an earlier one does not silently contradict it: it is a new record rather than an edit, it names the earlier decision and why it changed, it marks the old one superseded and keeps it in the log, and the old record's status links to its replacement. Each record has an owner, is reviewed before it is accepted, is written when the decision is made on one agreed template, and is listed in an index of a decision log that is started with the work and that the team reviews regularly.

This guideline covers how any delivery team writes, stores, links and supersedes a project or architecture decision record. It does not cover which technical option to choose: a guideline that requires one decision to be recorded, such as [adc.guideline.planning.data.datastore-selection](cookbook:6a653107-929d-418e-865d-636373a27b02), says what to record, and this one says how. Linking between project records in general belongs to [adc.guideline.planning.project-management.project-record-linking](cookbook:23e55c7c-c16e-40d1-88a0-4b51148d2660); this guideline's links are a decision record's links to the decisions it supersedes, to the issues that carry it out and to the code review that checks changes against it.

Each requirement of this guideline is a named rule under `## Rules`, stated with SHOULD, SHOULD NOT or MAY in capitals; no other text of it is a requirement. Following it means keeping each SHOULD rule below or stating why a record departs from it, and noting where a MAY rule is used.

