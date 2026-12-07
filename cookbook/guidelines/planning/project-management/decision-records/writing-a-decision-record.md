
This section is informative: it shows one way to keep the rules, not a required method.

1. Start the decision log when the work starts, and record each decision when it is made. Decide whether the choice is significant: it shapes the system's structure or key quality attributes, or it would be hard to reverse. Spotify leaves each team to agree what counts as significant. Determine the decision's scope and who decides at that level, and name the record's owner.
2. Pick one template and keep to it. Nygard's has Title, Status, Context, Decision and Consequences. MADR adds decision drivers, the considered options with their good and bad consequences, the chosen option with its justification, and a decision-makers field. A Y-statement puts the context, the concern, the chosen option, the rejected options, the quality achieved and the accepted downside in one sentence, and its author, Zimmermann, argues it is leaner than Nygard's five sections.
3. Fill in the context, the decision, the rationale, the options that lost and why, the decision-makers, the date, the status and every consequence, good and bad. Add a confidence level and what would trigger a revisit where it helps. State the decision drivers the options were weighed against.
4. Keep the record to one decision and a page or two. Explore the design in a separate document and link to it.
5. Store it with the log, openly, and link it to the issues that carry it out. On GitHub a pull request links to an issue by a supported keyword in the pull request's description or in a commit message. Jira links work items to connect work and surface dependencies across teams and spaces. List the record in the log's index.
6. Have the team review the record at least once before it is accepted; log4brains runs the review as a pull request. Share the record once it is reviewed, so the people it affects hear of it.
7. When a decision changes, write a new record. Name the old record in the new one, say why the decision changed, mark the old one superseded with a link to the new record, and keep it in the log. adr-tools creates the new record flagged as superseding the old one and changes the old one's status to say it is superseded by the new one; PEPs carry the same pair as the `Superseded-By` and `Replaces` headers.
8. Review the log regularly, and supersede any record whose context or consequences have changed.

Tools that keep a log: adr-tools creates and links records in the repository; log4brains publishes them as a static website, where only a record's status changes; Confluence's Decisions blueprint creates an index page that lists all the decisions in a space as its decision log; a Backstage plugin explores and searches records in a developer portal.

