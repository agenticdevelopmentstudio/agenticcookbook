# Research: decision-records

Researched 2026-12-06 at base commit `f7736c6`. Machine-readable record: `research.json`.

**Summary.** Seventeen of the eighteen rules hold at the strength they state. AWS, Microsoft (Azure Well-Architected), Google Cloud and the UK government's ADR framework agree with Nygard, MADR and Fowler on what a decision record holds:

- its context, the decision and the consequences, with the rationale and the options considered;
- who decided, a date and a status;
- one decision, kept short;
- a record only for significant decisions;
- an open, versioned store, and a check against the record in code review.

None of them edits an accepted record. A changed decision is written as a new record that supersedes the old one, and the old record is marked superseded with a link to its replacement.

One rule is contradicted. Prior rule `acknowledge-contradicted-decisions` (MUST): contradicted; the sources support SHOULD (`acknowledge-contradicted-decisions-prior`). AWS and Fowler state the practice at "should" (`aws-immutable-after-accept-or-reject`, `fowler-status-lifecycle`), and Nygard says a reversed record "may be marked" superseded (`nygard-status-values`). Azure writes it as a plain imperative inside advisory guidance (`azure-append-only-supersede`), and Google Cloud asks for the earlier decision and the reason it changed (`gcp-include-previous-decision`). Only PEP 1 says "must", for its Replaces header, and only inside its own process (`pep1-superseded-by-replaces`).

The topic is missing ten practices, and each gets a `new` verdict at SHOULD:

- decision-record-has-an-owner
- review-record-before-acceptance
- record-states-decision-drivers
- record-decision-when-made
- use-one-agreed-template
- decision-log-has-an-index
- keep-design-detail-out-of-decision-records
- keep-superseded-records-in-log
- match-decision-level-to-scope
- review-decision-log-regularly

No value in the rules needed a slot, and there are no splits.

Apple, Android and Windows have no bearing on this topic.

## Best practices

- **What a record holds.** Nygard's context section "describes the forces at play" (`nygard-context-forces`). A record lists every consequence, "not just the \"positive\" ones" (`nygard-all-consequences`). It carries a status, and a reversed decision is "marked as \"deprecated\" or \"superseded\" with a reference to its replacement" (`nygard-status-values`). The old record is kept and marked superseded (`nygard-keep-superseded`). The records stay visible to stakeholders as the team changes (`nygard-repository-visible`).
- **One decision, kept short.** Each record holds "a single decision" (`nygard-single-decision`) and runs one or two pages (`nygard-one-or-two-pages`), because "Large documents are never kept up to date" (`nygard-large-documents-not-kept-up`). Fowler asks for a couple of pages (`fowler-short-couple-of-pages`), typically a single page (`fowler-brevity-single-page`).
- **Significant decisions.** Nygard records decisions that affect structure, non-functional characteristics, dependencies, interfaces or construction techniques (`nygard-significant-decisions`). Spotify writes a record for each decision of significant impact and leaves each team to agree what significant means (`spotify-team-defines-significant`).
- **Rationale, alternatives and confidence.** Fowler's records hold "a brief rationale" (`fowler-brief-rationale`) and list "all the serious alternatives" with their pros and cons (`fowler-list-serious-alternatives`). They may also note the confidence level and what would trigger a re-evaluation (`fowler-confidence-level`). The GitHub engineering blog points to the "Alternatives Considered" and "Pros/Cons" sections as what explains a design (`ghblog-alternatives-considered`).
- **Status and supersession.** In Fowler, an ADR goes from proposed to accepted to superseded "with a link to the superseding ADR", and once accepted it "should never be reopened or changed" (`fowler-status-lifecycle`, `fowler-short-couple-of-pages`).
- **Where records live.** The common advice is to keep records in the source repository of the code they apply to (`fowler-keep-in-source-repo`).
- **When to write.** "ADRs capture the decision at the time it’s being made" (`ghblog-capture-at-time`). Writing the record before the pull requests improves their review (`ghblog-adr-before-pull-request`).
- **Backfill.** Decisions that were never documented stay unclear to new hires (`spotify-undocumented-decisions`). Peer review is one place such decisions turn up (`spotify-peer-review-finds-undocumented`).

## Known solutions

- **MADR** puts one decision and its rationale in each record (`madr-single-decision-and-rationale`). It has the following fields and sections:
  - a status that is proposed, rejected, accepted, deprecated or "superseded by ADR-0123" (`madr-status-values`);
  - a date (`madr-date-field`) and a list of decision-makers (`madr-decision-makers-field`);
  - decision drivers (`madr-decision-drivers`) and considered options (`madr-considered-options`);
  - a chosen option "because {justification}" (`madr-chosen-option-justified`) and consequences marked good and bad (`madr-good-and-bad-consequences`);
  - a confirmation section saying how compliance is checked through code review or an architecture test (`madr-confirmation`);
  - an optional link to the issue tracker (`madr-links-to-issue-systems`);
  - an optional note of confidence and when to revisit the decision (`madr-confidence-and-revisit`).

  It warns that hundreds of records become hard to find (`madr-finding-records-hard`).
- **The ADR community's definitions** say that an ADR captures a single decision (`adr-org-single-decision`) and that a project's ADRs together form its decision log (`adr-org-decision-log`). Many templates exist: MADR, Nygard's and Y-statements (`adr-templates-many-formats`). Nygard's template has title, status, context, decision and consequences (`adr-templates-nygard-structure`). The community holds that considered options with their pros and cons are crucial (`adr-templates-options-pros-cons`).
- **Y-statements** fit the decision into one sentence that names the alternatives "neglected" (`y-statement-neglected-alternatives`). Their author argues they are leaner than Nygard's five sections (`y-statements-leaner`).
- **adr-tools** writes a new record that supersedes an old one and updates the old record's status (`adr-tools-supersede-command`). Its link option writes a reverse link into the earlier record (`adr-tools-reverse-link`).
- **log4brains** treats an ADR as immutable, so that "Only its status can change" (`log4brains-immutable-status-changes`). It publishes the log as a static website with search (`log4brains-searchable`) and runs decisions through pull requests (`log4brains-pull-request-process`).
- **Other ADR tools.** pyadr manages the lifecycle from proposal through acceptance and rejection to deprecation and superseding (`adr-tooling-pyadr-lifecycle`). A developer-portal plugin searches ADRs (`adr-tooling-backstage-search`).
- **Proposal processes.** PEP 1 has these rules:
  - Rejected PEPs are kept on record (`pep1-rejected-recorded`).
  - Rejected ideas are recorded with the reasoning, so the same idea is not raised again (`pep1-rejected-ideas-reasoning`).
  - A PEP describes the alternate designs considered (`pep1-alternate-designs`).
  - The PEP-Delegate field records who makes the final decision (`pep1-delegate-records-decider`).
  - A PEP records its creation date (`pep1-created-date`), and a Resolution header links to the post that decided it (`pep1-resolution-link`).
  - A superseded PEP carries a Superseded-By header, and the newer PEP "must have a Replaces header" (`pep1-superseded-by-replaces`).
  - A resolved PEP becomes "a historical document" (`pep1-historical-document`), and the repository's revision history is the record (`pep1-revision-history`).

  The Rust RFC template asks:
  - what other designs were considered and why they were not chosen (`rust-rfc-alternatives-rationale`);
  - "Why should we *not* do this?" (`rust-rfc-drawbacks`);
  - for a start date (`rust-rfc-start-date`).
- **Decision logs and roles in trackers.** Confluence's Decisions blueprint creates an index page that "acts as your Decision Log" (`confluence-decision-log-index`). In DACI, one person, the Approver, makes the decision (`daci-single-approver`), and a Driver gets it made by the agreed date (`daci-driver`).

## Platform guidelines

- **AWS Prescriptive Guidance** has these rules:
  - A decision made without justification gets discussed again and again (`aws-intro-unjustified-decision`), and a decision that is not captured is forgotten (`aws-intro-not-captured`).
  - At a minimum, each ADR defines the context, the decision and the consequences (`aws-minimum-context-decision-consequences`), and it focuses on the reason for the decision (`aws-focus-on-reason`).
  - Every architecturally significant decision gets an ADR (`aws-adr-per-significant-decision`).
  - An accepted ADR "becomes immutable", and a different decision is a new ADR that supersedes it (`aws-accepted-immutable-supersede`). ADRs are treated as immutable once accepted or rejected, and the owner sets the old one's state to Superseded (`aws-immutable-after-accept-or-reject`).
  - A rejected ADR keeps the reason for the rejection (`aws-reject-with-reason`).
  - On acceptance the owner adds a timestamp, version and list of stakeholders (`aws-accept-timestamp-stakeholders`).
  - ADRs are a reference in code and architecture reviews (`aws-reference-in-reviews`), and a reviewer links the ADR that a change violates (`aws-code-review-links-adr`).
  - The team defines who owns each ADR (`aws-adr-ownership`).

  The AWS FAQ adds these:
  - The context names the solutions considered (`aws-faq-solutions-considered`).
  - The consequences name all known trade-offs, and each ADR has a status and a changelog (`aws-faq-all-trade-offs`).
  - The team reviews the ADR at least once before accepting it (`aws-faq-review-before-accepting`).

  The AWS best-practices page adds these:
  - Keep the history, and keep the old ADR in the decision log (`aws-preserve-history`).
  - Store ADRs centrally and link them from the documentation's main page (`aws-central-location`).
  - Schedule regular review meetings. AWS suggests a cadence for new projects but fixes none (`aws-schedule-reviews`).

  AWS's Architecture Blog adds these:
  - Focus each record on a single decision (`aws-blog-single-decision`).
  - Link the new ADR in the superseded document (`aws-blog-link-superseded`).
  - Keep design exploration in a separate design document (`aws-blog-separate-design`).
  - The author owns the record and gathers feedback before the decision is finalized (`aws-blog-author-owns`).
- **Microsoft Azure Well-Architected** has these rules:
  - The record documents the alternatives ruled out (`azure-alternatives-ruled-out`).
  - It includes only choices that affect structure or quality attributes or are hard to reverse (`azure-only-significant-choices`).
  - Existing workloads get records retroactively where the data is available (`azure-backfill-brownfield`).
  - The log is append-only: "Don't go back and edit accepted records", and a superseding record is linked to the original (`azure-append-only-supersede`).
  - Record the confidence level (`azure-confidence-level`) and track status (`azure-status-tracking`).
  - Avoid hiding consequences (`azure-avoid-hiding-consequences`), and always include context and rationale (`azure-justification-keeps-value`).
  - Keep records pithy (`azure-pithy-records`), and do not make them design guides (`azure-not-design-guides`).
  - Store the log openly. An unrecorded decision is later contradicted unknowingly (`azure-stored-openly`).
  - Log each phase of a multi-phase decision as its own record (`azure-split-phases`).
  - Start the log at the onset of the workload (`azure-start-at-onset`).
- **Google Cloud** has these rules:
  - An ADR captures the key options and the main requirements that drive the decision (`gcp-key-options`), with the decision and its reasons (`gcp-decision-and-reasons`).
  - It names the authors and the team (`gcp-authors-and-team`) and may carry a timestamp (`gcp-timestamp`).
  - An adjustment includes the previous decision and why it changed (`gcp-include-previous-decision`).
  - Keep ADRs in version control near the code (`gcp-version-control`), and mirror key decisions into a wiki for business owners (`gcp-wiki-for-access`).
- **UK government ADR framework** has these rules:
  - Use an agreed template with title, date, status, context, decision, consequences, stakeholders consulted and links (`gds-template-fields`).
  - An architecture decision affects a system's structure, quality attributes or behaviour (`gds-ad-definition`).
  - The decision's scope sets the level that decides it (`gds-decision-level`).
  - Submit the ADR for review and approval (`gds-submit-for-review`).
  - Share the approved ADR and keep it accessible (`gds-share-accessible`).
  - Review the ADR regularly (`gds-regular-review`). Its wording "update the ADR" sits against the vendors' supersede-not-edit rule, so only the regular review is taken from it.
- **Trackers.** GitHub links a pull request to an issue by a keyword (`github-docs-link-pr-to-issue`). Jira links work items to show related work (`jira-link-work-items`). This is how a record reaches the work that carries it out.
- **Method owners.** The Scrum Guide makes Product Owner decisions visible through the Product Backlog and the Increment, but prescribes no decision record (`scrum-decisions-visible-in-artifacts`). PRINCE2's issue register, read here through a secondary wiki, captures issues that need a decision (`prince2-issue-register-decisions`).

## The expert's view

Olaf Zimmermann, who wrote the Y-statement format and studies ADRs, gives the following advice.

- **What to do:**
  - Identify the decision makers, so they are accountable (`zimmermann-identify-decision-makers`).
  - Disclose your confidence level (`zimmermann-disclose-confidence`).
  - Do not defer making and capturing high-impact decisions (`zimmermann-do-not-defer`).
  - Decide on a single template and stick to it (`zimmermann-single-template`).
  - Keep detailed design in documents made for it (`zimmermann-detail-in-separate-documents`).
  - Hold regular ADR reviews and retrospectives (`zimmermann-regular-reviews`).
- **Anti-patterns:**
  - Dummy Alternative: an option made up to make the preferred one shine (`zimmermann-dummy-alternative`).
  - Sprint: only one option is considered (`zimmermann-sprint-one-option`).
  - Fairy Tale: pros only (`zimmermann-fairy-tale`).
  - Free Lunch Coupon: the difficult consequences are hidden (`zimmermann-free-lunch-coupon`).
  - Mega-ADR: architecture documentation stuffed into multi-page records (`zimmermann-mega-adr`).
- **Common mistakes:**
  - The considered options are not recorded. "A decision that does not identify alternatives and chooses one of them is not a decision" (`zimmermann-alternatives-not-recorded`).
  - The rejection of alternatives is not justified sufficiently (`zimmermann-rejection-justified`).
  - No negative consequences are stated (`zimmermann-no-negative-consequences`).
  - The context is underspecified (`zimmermann-context-underspecified`).
  - Evaluation criteria are not made explicit (`zimmermann-criteria-explicit`), or are reverse-engineered from the preferred option (`zimmermann-criteria-reverse-engineered`).
  - The template is applied inconsistently (`zimmermann-template-inconsistent`).

  He also notes that a decision uncovered in an existing system need not discuss its alternatives in depth (`zimmermann-backfill-alternatives-light`).
- **Where he differs.** Zimmermann allows outdated ADRs to be marked superseded "(or even delete them from your log)" (`zimmermann-supersede-or-delete`). AWS keeps the old ADR in the decision log (`aws-preserve-history`), Nygard keeps it (`nygard-keep-superseded`), and PEP 1 makes it a historical document (`pep1-historical-document`). keep-superseded-records-in-log therefore stands at SHOULD on those sources, and Zimmermann's aside is the exception.

## Verdicts

- **Supported at their stated strength.** These seventeen rules hold:
  - record-decisions-with-full-context
  - capture-rationale-alternatives-and-decider
  - decision-has-rationale-and-decider
  - alternatives-are-recorded
  - no-dummy-alternatives
  - record-consequences-good-and-bad
  - record-decision-date
  - record-status-lifecycle
  - one-decision-per-short-record
  - record-significant-decisions-only
  - record-rejected-proposals
  - record-confidence-level (MAY)
  - decisions-findable-and-linked
  - decision-links-to-its-work
  - supersede-never-edit-accepted-records
  - supersession-links-both-ways
  - backfill-undocumented-decisions (MAY)

  Every rule not marked MAY is SHOULD.

  no-dummy-alternatives rests on one expert alone (`zimmermann-dummy-alternative`, `zimmermann-criteria-reverse-engineered`).
- **Contradicted.** Prior rule `acknowledge-contradicted-decisions` (MUST): contradicted; the sources support SHOULD (`acknowledge-contradicted-decisions-prior`). The practice it states, a new record that names the earlier one and marks it superseded, is supported. Only the MUST is not.
- **Decision supersession** is covered by four rules:
  - supersede-never-edit-accepted-records
  - supersession-links-both-ways
  - acknowledge-contradicted-decisions, at SHOULD
  - keep-superseded-records-in-log, the new rule
- **New, all at SHOULD:**
  - decision-record-has-an-owner (`aws-adr-ownership`, `aws-blog-author-owns`, `aws-preserve-history`, `daci-driver`)
  - review-record-before-acceptance (`aws-faq-review-before-accepting`, `gds-submit-for-review`, `aws-blog-author-owns`, `log4brains-pull-request-process`)
  - record-states-decision-drivers (`madr-decision-drivers`, `gcp-key-options`, `zimmermann-criteria-explicit`, `nygard-context-forces`)
  - record-decision-when-made (`ghblog-capture-at-time`, `zimmermann-do-not-defer`, `azure-start-at-onset`)
  - use-one-agreed-template (`gds-template-fields`, `zimmermann-single-template`, `zimmermann-template-inconsistent`, `adr-templates-many-formats`, `y-statements-leaner`)
  - decision-log-has-an-index (`confluence-decision-log-index`, `aws-central-location`, `adr-org-decision-log`, `madr-finding-records-hard`, `log4brains-searchable`, `adr-tooling-backstage-search`)
  - keep-design-detail-out-of-decision-records (`aws-blog-separate-design`, `azure-not-design-guides`, `zimmermann-detail-in-separate-documents`)
  - keep-superseded-records-in-log (`nygard-keep-superseded`, `aws-preserve-history`, `pep1-historical-document`, `pep1-resolution-link`, `log4brains-immutable-status-changes`, `zimmermann-supersede-or-delete`)
  - match-decision-level-to-scope (`gds-decision-level`, `daci-single-approver`)
  - review-decision-log-regularly (`aws-schedule-reviews`, `zimmermann-regular-reviews`, `gds-regular-review`). The sources fix no interval.
