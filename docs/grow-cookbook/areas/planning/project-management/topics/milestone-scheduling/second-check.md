## assess-network-for-circular-logic
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: GAO-16-89G (Best Practice 2) holds the quote word for word, at "should be assessed" strength, and it includes "an activity cannot have its successor also be its predecessor."

## topological-order-iff-acyclic
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The graphlib docs hold both sentences verbatim. They also add that the first and last nodes of the reported cycle are the same.

## topological-sort-detects-cycles
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: All three Wikipedia sentences are present: the Kahn's-algorithm "Otherwise… topological sort is impossible," the canonical scheduling application, and the critical-path basis. It is a secondary source.

## jira-cyclic-links-detected-after
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The article says to query the DB, export the links to CSV, scan it and print each cyclic link, then remove one link per cycle in the UI. It never says Jira prevents cycles. Scope caveats: the article is marked "Data Center only," and it "only detects loops of the same Issue Link Type."

## ms-project-refuses-circular-dependency
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The Planning Wizard page holds all three sentences verbatim. The wizard also offers "Continue," which creates the circular dependency and stops calculations, so the claim's "offers to cancel" is correct. The claim id's "refuses" would overstate it.

## consider-tracking-finer-than-reporting
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: GAO says "Program managers should consider tracking progress in the schedule more frequently than the reporting period," with the monthly/weekly example. The claim keeps the "should consider" strength.

## linear-milestones-optional-date
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: All three sentences are on the Linear page. The progress sentence sits under "Milestones progress," so it does refer to milestones.

## schedule-narrative-explains-changes
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: GAO's "Schedule Narrative" section holds both parts verbatim; the list items are bullets, so only formatting differs. The narrative "should contain, at a minimum," the key milestone status (including the program finish date) and explanations for changes in key dates.

## github-status-updates
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: GitHub Docs: "You can set a status, such as "On track" or "At risk", to allow people to quickly determine…", "You can also set start dates and target dates.", and "Your status update can also contain a message…". The quote's [...] elision is faithful.

## linear-project-health-updates
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Linear's page holds the health-indicator sentence and "It covers information such as project delays, changes in the target date, assignment of new leads, progress towards milestones, and overall progress."

## github-define-blocked-by-and-one-target-date
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both sentences are verbatim on GitHub's "Best practices for Projects" page, in the imperative.

## jira-flag-impediment
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote supports flagging a work item as "important or blocked" and an optional comment ("You may want to do this to indicate your reason"). It does not contain "impediment." The page does say elsewhere that the Flagged field "has only one value: Impediment." Adding that sentence to the quote would make it support the claim.
- correction: refuted (quote-found yes, supports-claim partly); trust 75 -> 55; a rule citing it cannot carry MUST

## github-issue-dependencies
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both sentences are verbatim on the GitHub Docs page, including "so you can easily identify bottlenecks."

## prince2-issue-includes-concern
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The PeopleCert article by a PRINCE2 7 co-author holds both sentences. It is an article, not the manual. The source puts "anything that could affect the project" in double quotes rather than single.

## milestone-has-clear-completion-conditions
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: GAO: "A milestone should have clear conditions for completion." It is verbatim, at should strength.

## float-is-not-contingency
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: GAO holds its part ("Notice that contingency is not the same as total float"), and NASA SP-2010-3403 holds its part verbatim ("should not be considered as schedule margin"). Each citation holds only the part attributed to it.

## contingency-under-change-control
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Both sentences are verbatim in GAO's schedule-contingency discussion.

## variance-root-cause-and-impact
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: NASA holds the sentence verbatim. Its "It is very important to routinely conduct comparisons" supports the claim's should-level wording.

## reforecast-work-left-before-status-date
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- citation 2: holds-quote
- result: confirmed
- note: NASA holds the "Do not leave any task or milestone un-progressed…" instruction verbatim. GAO holds "No dates in the past should be estimated; no dates in the future are actual dates." Each citation holds only its own attributed part.

## rolling-wave-near-term-detail
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- citation 2: holds-quote
- result: refuted
- note: The quoted sentences support only "near term in greater/discrete detail." Neither says later work is held at summary level and refined as it approaches. The sentences right after NASA's quote do say it: "Tasks that are scheduled to occur farther into the future may be planned at a more summary level of detail…" and "as future summary level tasks come into the near-term window, they should be planned to a greater level of discrete and measurable detail." Extending the quote would make it support the claim.
- correction: refuted (quote-found yes, supports-claim partly); trust 75 -> 55; a rule citing it cannot carry MUST
