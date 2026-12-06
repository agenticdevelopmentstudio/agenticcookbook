# Research: project-record-linking

Researched 2026-12-06 (all sources accessed 2026-12-06) at base commit `f7736c6943a7d03f4426f4cf02638d12b705ddf8`. The claims, quotes, citations and verdicts are in `research.json`; each finding below names its claim id.

Scope: how a delivery team's project records (risks, decisions, dependencies, issues, milestones, tasks) reference each other and the findings that raised them. It covers which record carries each link, which links are two-way, how a link names its target so it survives a move or close, and how links are checked. Fields belonging to a single record type stay with that record's own topic. Safety-critical requirements traceability is used only as context, for link direction and link checking.

Apple, Android and Windows have no bearing on this topic. The platforms it touches are the issue trackers (GitHub, Jira, GitLab, Linear), the project methods (PRINCE2, Scrum, SAFe), the web's identifier guidance (W3C), and the traceability tools.

All fifteen listed rules are supported at their stated strength. None is contradicted, unsupported or a slot, so no prior-text claim was needed. The research adds three new practices and one slot, and there are no splits.

## Best practices

- **Every record has a unique identifier used to reference it.** PRINCE2 practice and RAID-log guidance each say this in their own words (`bp-unique-id-to-reference`). PRINCE2's own template makes it a quality criterion (`pg-prince2-unique-ids`). `record-has-unique-stable-id` is supported at SHOULD.
- **Identifiers are never reused and never change.** Decision records are numbered monotonically and "Numbers will not be reused" (`bp-ids-never-reused`). W3C: "A cool URI is one which does not change" (`bp-identifier-does-not-change`). When trackers must re-key a moved record, they redirect the old key (`pg-moved-records-keep-old-names`). `id-never-reused-or-renamed` is supported at SHOULD.
- **An identifier carries no status.** W3C: "Keep the status out of the name", because the document needs a persistent identifier "whatever its status is" (`bp-identifier-carries-no-status`). `identifier-carries-no-status` is supported at SHOULD. The support comes from one publisher, by analogy from URIs to record identifiers.
- **Superseding links both ways, and the old record is kept.** Microsoft Learn: "write a new record that supersedes the original and link the two together". Nygard: mark it superseded "with a reference to its replacement" (`bp-supersede-and-link-both`). The old record is kept and marked, and the log is append-only (`bp-keep-old-record-mark-superseded`). `superseding-record-links-both-ways` is supported at SHOULD.
- **Traceability runs both ways.** Gotel and Finkelstein's definition, as quoted on Wikipedia, is to follow an item "in both a forwards and backwards direction", from its origins onward (`bp-bidirectional-traceability`).
- **A realised risk is connected to its issue.** "A risk becomes an issue once it materializes", and practitioners connect "an issue report to a specific risk" (`bp-risk-becomes-issue-linked`). This is offered as a tip, and so supports `realised-risk-links-to-its-issue` at its stated MAY.

## Known solutions

**Naming the target by identifier.** Each tool links to a record by its identifier:

| Tool | How it names the target | Claim |
|---|---|---|
| GitHub | `#n` becomes a link and adds a backlink by default | `ks-github-autolink-backlink` |
| GitHub, across repositories | `owner/repo#n` | `ks-github-cross-repo-reference` |
| Jira | Project-prefixed key, quoted in commits | `ks-jira-key-names-target` |
| Doorstop | A child's link holds the parent's UID | `ks-doorstop-child-links-parent` |
| GitHub duplicates | "Duplicate of" plus a number | `ks-github-duplicate-of` |

`link-names-target-by-id` is supported at SHOULD, as a convention shared across trackers.

**Typed links with a reading for each end:**

| Tool | Model | Claim |
|---|---|---|
| Jira | Link types such as blocks / is blocked by and duplicates / is duplicated by, each with an outward and an inward description | `ks-jira-typed-links-two-descriptions` |
| GitLab | Bi-directional relates to, blocks and is blocked by | `ks-gitlab-bidirectional-links` |
| Linear | Blocked by and Blocks in each issue's sidebar | `ks-linear-relations` |
| Sphinx-Needs | An incoming text for each link type | `ks-sphinx-needs-incoming-outgoing` |
| adr-tools | A LINK and a REVERSE-LINK description written into both records | `ks-adr-tools-reverse-link` |

`typed-links-with-both-readings` is supported at SHOULD.

**Recorded once, shown both ways.** Jira calls a link "a bi-directional connection", and in GitLab removal takes it "from both items" (`ks-two-way-link-shown-both-ways`). Linear and GitHub's backlinks behave the same way. `two-way-link-recorded-once-shown-both-ways` is supported at SHOULD, the strength a convergent tool convention gives.

**Blockers:**
- GitHub sets a dependency from the blocked issue ("Mark as blocked by") and flags blocked issues on boards (`ks-github-dependencies`).
- Linear, GitLab and Jira each carry a blocked-by relation.

Together with the platform guidance below, this supports `blocked-record-names-its-blocker` at SHOULD.

**The smaller record carries the link to the larger one:**

| Tool | What carries the link | Claim |
|---|---|---|
| GitHub sub-issues | The sub-issue shows "their relationship to the parent issue" | `ks-github-sub-issues` |
| GitHub milestones | The issue is associated with the milestone | `ks-github-milestones` |
| GitHub closing keywords | The pull request names the issue it resolves | `ks-github-closing-keywords` |
| Doorstop | The child stores the parent's UID | `ks-doorstop-child-links-parent` |

`child-record-carries-parent-link` is supported at its stated MAY.

**Closing instead of deleting.**
- Linear keeps a resolved blocker as a Related link (`ks-linear-relations`).
- Linear moves duplicates into a reserved Duplicate status and does not remove them (`ks-linear-duplicate-status`).

**Checking for dangling links.**
- Doorstop reports "an invalid or unknown UID" at ERROR level (`ks-doorstop-unknown-uid-error`).
- Sphinx-Needs sets `has_dead_links` and warns unless `allow_dead_links` is set (`ks-sphinx-needs-dead-links`).
- The two tools converge on the check (`ks-dangling-link-checks`).

`check-links-for-dangling-targets` is supported at SHOULD.

**Suspect links.** IBM, Doorstop and Jama each mark a link suspect when an end changes, and IBM also when the link is new (`ks-suspect-links`). Each tool offers this as an option, which supports `mark-changed-links-suspect` at its stated MAY.

**Unlinked items.**
- Doorstop warns when an item "has no links", and MathWorks highlights the rows and columns of a traceability matrix that have no links (`ks-unlinked-items-reported`).
- The matrix itself is a standard view (`ks-traceability-matrix`).

`report-unlinked-records` is supported at its stated MAY.

**How the tools compare.**
- The trackers (GitHub, Jira, GitLab, Linear) build linking into records and show both sides automatically. Their checks are limited: a deleted target simply can't be found.
- The file-based tools (adr-tools, Doorstop, Sphinx-Needs) store the link in the record's text, so they must write the reverse reading themselves (adr-tools) or compute it (Sphinx-Needs). They also add explicit dangling, suspect and unlinked checks.

## Platform guidelines

**PRINCE2**, from the official 2009 template and public summaries:
- Each issue is "uniquely identified, including information about which product they refer to" (`pg-prince2-unique-ids`).
- An issue entry that turns out to be a risk is "transferred to the Risk Register and the entries annotated accordingly" (`pg-prince2-risk-transfer-annotated`).
- The registers may form one "integrated project register" (`pg-prince2-integrated-register`).
- A resolved entry is closed (`pg-prince2-closed-not-removed`).

**GitHub's best-practices guidance:**
- "maintain a single source of truth" and "Link to related issues" (`pg-github-single-source-and-links`). This supports `link-instead-of-copy` at SHOULD.
- "clearly define which issues are blocked by, or blocking, other issues" (`pg-github-define-blockers`).

**Deletion.**
- A deleted GitHub issue's URL shows that the page "can't be found".
- Jira deletions "can't be recovered", and Jira offers Archive at the point of deletion (`pg-deleted-record-breaks-links`).

With the decision-record and PRINCE2 claims, this supports `close-or-supersede-never-delete` at SHOULD. It also shows why a dangling-link check is needed.

**Moves.** Jira redirects a moved issue's previous key and URL, and GitHub redirects a transferred issue's original URL (`pg-moved-records-keep-old-names`).

**Scrum and SAFe** fix no linking convention:
- The Scrum Guide leaves backlog item attributes to the domain (`pg-scrum-guide-leaves-attributes`).
- SAFe's PI Planning makes dependencies visible on a planning board (`pg-safe-planning-board-dependencies`).

**Others.** PMI, ISO 21502, ISO 31000, the Kanban Guide and LeSS gave nothing fetchable on this topic (see limitations in `research.json`).

## The expert's view

**What to do.**
- Give every record a permanent identifier and link by it.
- Write each relationship once, as a typed link that reads correctly from both ends.
- Keep closed and superseded records, so that links never dangle.
- Check links mechanically: unknown targets, suspect links after a change, and records with no links.

**What people get wrong.**
- **Links that are missing when they are needed.** An industrial report found "the fundamental traceability links between requirements and test cases were missing", which "impeded" the fix (`ev-missing-links-impede`).
- **Decisions that are never recorded.** These get forgotten and then contradicted (`ev-unrecorded-decisions-contradicted`).
- **Keying a link on a display key that changes when the record moves.** One integration had to start storing the tracker's immutable internal ID next to the key (`ev-stable-id-survives-key-change`). This is the failure that `id-never-reused-or-renamed` prevents.
- **Treating supersede-versus-amend as settled.** The guidance is not to alter a decision record but to supersede it. One practitioner reports that amending in place with a dated note "has worked better for our teams" (`ev-supersede-not-edit-debated`). This concerns editing a record's content. It does not contradict linking superseding records both ways, and it does not make deletion acceptable.

**New practices the sources support.** No listed rule covers these:
- **`link-across-projects-qualifies-target`** (new, SHOULD): a link to a record in another project names the project as well as the number. Sources: `ks-github-cross-repo-reference`, `ks-jira-key-names-target`.
- **`record-links-to-the-finding-that-raised-it`** (new, SHOULD; the cross-artifact linking subject): a record raised from a review comment, finding or other artifact links back to it. Sources: `ks-github-issue-from-comment`, `bp-bidirectional-traceability`, `pg-prince2-unique-ids`.
- **`duplicate-closed-with-link-to-original`** (new, SHOULD): a duplicate is closed with a link to the record it duplicates, not deleted. Sources: `ks-github-duplicate-of`, `ks-linear-duplicate-status`, `ks-jira-typed-links-two-descriptions`.

**Slot `dangling-link-severity`** (verdict `dangling-link-report-level`): the sources agree that dangling links are reported, but not how severely. Doorstop reports an error (`ks-doorstop-unknown-uid-error`). Sphinx-Needs warns, and lets a team silence the warning per link type (`ks-sphinx-needs-dead-links`). The level is a team's choice.
