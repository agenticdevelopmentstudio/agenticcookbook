# Research: dependency-tracking

Researched 2026-12-06 by the grow-cookbook research agent. Scope: how a delivery team maps and tracks the delivery dependencies it waits on (other teams, vendors, tasks, decisions), each with a type, owner, status and need-by date, and how one at risk or blocked is flagged and escalated before it delays a milestone. Software dependencies, milestone chains, cycle detection and the critical path are out of scope. Every finding names the claim in `research.json` that holds its source and verbatim quote.

## Best practices

- PRINCE2, as quoted by APM / INCOSE UK guidance, splits dependencies into internal (between activities under the project manager's control) and external (beyond that control, such as another project's product or a programme decision) (apm-prince2-internal-external). MSP uses three types instead (internal, intra, external), and the same guidance says different labels suit a different boundary, so the type vocabulary is the team's choice (apm-msp-three-dependency-types).
- Frame each dependency as a statement: "We are dependent on X to deliver Y on date Z in order for us to deliver AA" (apm-dependency-statement).
- Test an assumption that someone else will deliver, and detail it until it is defined as a dependency (apm-test-assumption).
- Document each dependency's type, source, specification and timeline (apm-document-type-source-spec-timeline).
- Agree the timeline with the dependency's source and confirm it is achievable, resources included (apm-agree-timelines-with-source). Sign off a dependency agreement that sets out commitments, responsibility and accountability (apm-signoff-agreement).
- Monitor and control the dependency for its whole life (apm-monitor-throughout-life).
- Treat an uncertain dependency as a source of risk, with a management plan, and put threats to it on the risk register (apm-risk-with-management-plan). Review a late or off-spec threat against its schedule impact on milestones (apm-review-against-milestones).
- Identify dependencies together, so both those already known and those likely to come are covered (apm-joint-identification).
- In extreme cases, re-scope the work to remove a difficult dependency, for example by bringing its delivery inside the project (apm-rescope-extreme).

## Known solutions

- **GitHub.** Issue dependencies record "blocked by" and "blocking" links, and blocked issues get a Blocked icon on boards (github-issue-dependencies). GitHub's best-practice page says to define blocked-by and blocking relationships clearly (github-projects-define-blockers) and to keep one source of truth, so a changed date is updated in one place (github-single-source-of-truth). Project status updates carry a status such as On track or At risk, plus start and target dates (github-project-status-updates).
- **Linear.** Blocking issues show an orange flag and blocked issues a red flag. Once a blocker is resolved, the relation moves under Related rather than disappearing (linear-blocked-by-flags). Project and initiative updates carry a health of On track, At risk or Off track (linear-health-values). Reminders can be set at a chosen interval; an overdue update gets a dashed outline, and a long-inactive project turns grey (linear-update-staleness). On the timeline, a violated project dependency is drawn in red (linear-project-dependency-violated).
- **Jira.** A flag marks a work item as important or blocked using a single Impediment value, colours the card yellow, and can carry a comment giving the reason (jira-flag). In plans, a dependency arrow turns red when the dependency is off track (jira-plans-off-track).
- **Azure Boards.** Delivery Plans track predecessor and successor links across teams. When a successor is scheduled before its predecessor, red conflict indicators appear (azure-dependency-conflicts-flagged). Microsoft's best practices are to check dependency status during sprint planning and reviews (azure-regular-review), to use one link type consistently (azure-consistent-link-types), and to address red indicators promptly (azure-address-red-promptly).
- **How they compare.** All four tools link the blocked item to the item blocking it and mark trouble visibly. None shares a status set: GitHub offers a binary Blocked icon and its own project statuses, Linear has three health values, and Jira has a single flag. So the status vocabulary stays a team choice. Only Linear makes a stale update visible on its own.

## Platform guidelines

Apple, Android and Windows guidelines do not bear on this topic. Here the relevant "platforms" are a government delivery standard, the delivery methods' own guides, and (above) the trackers' documentation.

- **GovS 002 (UK government project delivery standard).**
  - Dependencies between work components should be minimised (govs002-minimise-dependencies).
  - Dependencies between activities and other work components should be defined (govs002-define-dependencies).
  - Plans should be collated with the interdependencies identified within and outside the portfolio (govs002-plan-collated-with-interdependencies).
  - Monitoring covers interdependency risk, and reports cover the risks and issues that prevail and the decisions needed (govs002-report-risks-interdependencies).
  - Risks an owner cannot resolve are escalated (govs002-escalate-unresolved), within tolerances set so that smaller deviations need no escalation (govs002-tolerances).
- **Scrum Guide.** The Scrum Master causes impediments to be removed, and the Daily Scrum surfaces them. The guide never mentions dependencies; a blocked dependency is handled as an impediment (scrum-guide-impediments).
- **Kanban Guide.** Unblocking blocked work is part of actively managing the workflow. Active items are reviewed continuously, at regular intervals, or both; the guide leaves that choice open (kanban-guide-unblock-and-review).
- **SAFe.** PI Planning identifies cross-team dependencies and produces a planning board showing delivery dates and dependencies (safe-pi-planning-dependencies). The ART Sync is where cross-team impediments that teams cannot resolve locally get escalated (safe-art-sync-escalation).
- **LeSS.** Teams coordinate directly with each other, or send a scout to monitor an interface (less-just-talk-and-scouts). Feature teams are organised to minimise dependencies between teams (less-feature-teams-minimise).
- **PRINCE2** (from prince2.wiki, because the manual could not be reached). An exception is raised once a forecast shows the work will go beyond tolerance (prince2-exception-forecast). The levels above set the tolerances (prince2-tolerances-set-above). The one-month time tolerance in its worked example is an illustration, not a fixed value (prince2-mbe-time-tolerance). These sources tie escalation to a forecast measured against tolerance, not to a date that has already passed.

## The expert's view

- **What people get wrong.** Practitioners name three difficulties: identifying the dependency, agreeing who owns it, and pinning down what it is and when it is needed (apm-common-difficulties). Dependencies found late are harder to manage, and any that go unidentified or untracked become disrupters (ntt-identify-early).
- **Owner and date.** Every dependency needs a clear date and an accountable owner (ntt-owner-and-date). Record the required-by date: when the work needs the input to keep to plan (projectone-required-by-date). Supplier and consumer agree that date, and the supplier must be able to meet it before the dependency counts as agreed (projectone-date-agreed-supplier-consumer).
- **The other side.** The party producing the input is consulted and agrees before anyone relies on it (projectone-supplier-agrees). The consumer manages the dependency and works with the supplier to get it delivered (projectone-consumer-owns).
- **Review and report.** Review dependencies regularly, because their status changes (ntt-review-regularly). Monitor fulfilment once work is under way (projectone-regular-monitoring). Document each dependency's risk, and let that risk drive its RAG status and escalation (ntt-risk-drives-rag-escalation). Keep communication open with those delivering the dependency and those it affects (ntt-communicate-with-impacted), and make sure the team understands what a change or delay to the date means (projectone-communicate-impact-of-changes).
- **Plan for lateness.** Never assume a dependency will arrive on time (projectone-never-assume-on-time). Expect what another group delivers to be late, broken or incomplete, and do not depend on it until you can evaluate it (gunnerson-plan-for-late). Scouting the component, by specifying, testing and watching its intermediate drops, tells you when to adopt it (gunnerson-scout-the-component).
- **Blockers.** Mark blocked work with a short reason that says enough to recall the cause (leopold-red-blocker-reason). Count the days blocked with a tick at each stand-up (leopold-count-days-blocked). Keep resolved blockers (leopold-keep-resolved-blockers) and cluster them by internal or external cause, tallying the days blocked in each cluster (leopold-cluster-blockers).
- **Fewer dependencies.** DORA's research favours an architecture and organisation that minimise dependencies, so teams can finish work without fine-grained coordination outside the team (dora-loosely-coupled). A teaching model attributed to Troy Magennis holds that each team dependency halves the chance of finishing on time. It is a model, not a measured result (magennis-each-dependency-halves). A preliminary interview study at two fintech companies found that dependencies on support functions and on external entities caused the most delay (tkalich-support-functions-external-delay).
- **How teams interact.** Dependencies get messy when nobody defines how two teams work together. Naming the interaction mode makes it clear (team-topologies-define-interaction).
- **Practices no current rule covers:**
  - Keep each dependency's data in one source of truth (github-single-source-of-truth, azure-consistent-link-types).
  - Close a dependency only once its delivery has been received and accepted (projectone-close-on-acceptance).
  - Define how the two teams interact over a dependency (team-topologies-define-interaction).
