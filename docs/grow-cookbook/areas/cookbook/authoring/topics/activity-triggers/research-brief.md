# Research brief: activity-triggers

- **Area:** `cookbook/authoring`
- **Topic:** `activity-triggers` (existing, integrated once; this is a whole-topic re-run under the rules of `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`; the old run is archived in `run-1/`)
- **Artifact:** `cookbook/guidelines/cookbook/authoring/activity-triggers`
- **Base commit:** `b4b0dac67452d9cbce20f757133c7d0043293b2a` (`base.txt`)
- **Research type:** Technology / software (intent Decide; domain retrieval and agent context selection; method specification, tool documentation and published evaluations).
- **Research bar:** Technology / software, no escalation (owner ruling, Owner question 6: "no escalation for any topic. Each keeps its proposed bar. Any metric claim in activity-triggers takes the Statistical bar, as the plan already says."). **Every metric claim** (a precision, recall, accuracy or token figure, or any evidence that filtering by activity improves or harms agent results) takes the *Statistical* bar: name the study, its sample, its measure and its result, and score it on that bar.

## Scope

The cookbook's `triggers` field (the activity tags a guideline carries so an
agent loads only the guidelines relevant to what it is doing now), the
controlled vocabulary of trigger values, how a guideline chooses its
triggers, how the vocabulary is governed (added to, renamed, retired, with
the artifacts migrated), the trigger index an agent queries, the checkpoint
pattern of loading (always, on activity, pre-commit, pre-PR), and how the
cookbook checks that trigger-filtered loading picks the guidelines a task
needs.

**Not this topic's, cite never restate:**
- keyword case (RFC 8174) and the severity a rule's keyword gives a lint
  finding: `cookbook/guidelines/cookbook/authoring/requirement-keywords`
  (owner ruling Q10 + Q11). Judge only the structural part of a rule that
  rests on them, and say so in the verdict's research.md line.
- who owns a statement, what earns a rule its strength, how a value no source
  fixes becomes a slot, and how rules are renamed and merged:
  `cookbook/guidelines/cookbook/authoring/rule-ownership-and-strength`.
- context loading in general (just-in-time retrieval, not front-loading
  context): `cookbook/guidelines/implementing/skills-and-agents/context-and-memory-management`.
  Research only the cookbook's own activity selector.


## Research questions (from the area plan, verbatim)

1. Best practice: how should a set of rules be selected for the task in hand: tag-based filtering, a controlled vocabulary of activities, and checkpoint loading (always, on activity, pre-commit, pre-PR)?
2. Known solutions: how do retrieval and agent systems select context by task (Claude Code skills' descriptions and path rules, Cursor rules' globs and descriptions, retrieval-augmented generation with metadata filters), and how does each compare with the trigger guide's 28 canonical triggers and its 1–5 triggers per guideline?
3. Platform guidelines: what do Anthropic's, OpenAI's and other agent hosts' published guidance say about loading instructions conditionally, and what do controlled-vocabulary standards (ISO 25964, SKOS) say about a small fixed vocabulary?
4. The expert's view: what do retrieval and agent-context practitioners say about the precision and recall of tag-filtered loading, and about missing a rule because its tag did not match?
5. **Trigger vocabulary governance**: find how controlled vocabularies are extended, renamed and retired (ISO 25964, SKOS, taxonomy governance practice), and state the procedure for adding, renaming or retiring a trigger and migrating the artifacts that carry it.
6. **Trigger selection evaluation**: find how retrieval systems measure context selection (precision, recall, labelled task sets), and state how the cookbook checks that trigger-filtered loading picks the guidelines a task needs; each metric claim takes the *Statistical* bar.

## The four questions (verbatim)

1. **Best practices:** what is current best practice for this topic?
2. **Known solutions:** what solutions, patterns, libraries and tools already exist, and how do they compare?
3. **Platform guidelines:** what do the platform owners' own guidelines say, for each platform the topic touches (Apple, Android, Windows, web, the databases and runtimes concerned)?
4. **The expert's view:** if we hired an expert consultant in this topic, what would they tell us: what to do, what to avoid, and what people usually get wrong?

For this topic the "platforms" are the agent hosts that load instructions
conditionally (Anthropic's Claude Code skills, memory and path rules;
OpenAI's AGENTS.md and Codex guidance; Cursor rules; GitHub Copilot custom
instructions), the controlled-vocabulary standards (ISO 25964, W3C SKOS),
and the retrieval evaluation literature (precision, recall, labelled task
sets).

## Method

- Research to `cookbook/guidelines/researching/process/research-methodology-and-sources`, using its source catalogue for the domain. Primary sources (specifications, standards, the vendors' own documentation) come before secondary ones; a secondary source only for what no primary source covers, said so in the claim's trust basis.
- This is fresh research. The artifact's present `research/` is replaced by yours: never copy a claim, quote or verdict from it, and never treat the rules below, or any cookbook text, as a source.
- Verify every rule below. Each is quoted **verbatim**, with the file it is in and the base commit, as a claim to check, never as a source. The rule's citation, at the end of its bullet in the file, is left out of the quote: it pointed at the research being replaced.
- Score each claim 0–100 per `cookbook/guidelines/researching/evidence/verification-and-trust-scoring`, applying `cite-the-claim-not-the-document`, `independence-before-corroboration`, `domain-stratified-trust`, `suppress-unsupported-confidence` and `provenance-at-generation-time`.
- Settle each verdict by the rules in the research prompt (rule 2 strength, then rule 4 slot, then a real split). A MUST is `supported` only by a source that requires the practice; sources that recommend it make the rule `contradicted`, to be written at SHOULD. A rule that fixes a value (a number, a cap, a list a team could choose otherwise) that the sources support having but do not fix is a `slot`, naming its `-prior` claim.
- A rule that is a tool's behaviour (what `cookr` compiles, indexes or validates) rather than a practice: judge whether the research supports the practice it encodes; where no outside source speaks to it at all, it is `unsupported` with its `-prior` claim, and research.md says why.
- Find what the topic is missing: practice the research finds that no rule covers, each a `new` verdict naming the rule stage 3 will write, at the strength its sources support.
- A rule's `-prior` claim: `url` `git:b4b0dac67452d9cbce20f757133c7d0043293b2a:cookbook/guidelines/cookbook/authoring/activity-triggers/rules.md`, `title` `activity-triggers (rules.md)`.

## Rules to verify

Each rule below is named; the names are fixed from here on. Rules marked
**no RFC keyword** have no MUST, SHOULD or MAY in their text (outside code
spans).

### From `cookbook/guidelines/cookbook/authoring/activity-triggers/rules.md` at `b4b0dac67452d9cbce20f757133c7d0043293b2a`

1. **load-by-activity-not-all**:
   > An agent SHOULD load guidelines by activity, not all of them: Instead of loading every guideline into context, agents query by activity to get the 10-20 that matter right now. Guidelines are the opposite: numerous, specific, and most are irrelevant to any given task. Loading all of them wastes context and dilutes signal.

2. **filter-only-when-corpus-outgrows-context**:
   > A corpus of guidelines small enough to fit in the prompt (Anthropic puts the line at about 200,000 tokens) MAY be loaded whole instead of filtered by trigger, since past a point more loaded documents buy little: 50 retrieved documents instead of 20 improved accuracy only marginally.

3. **guideline-declares-activities**:
   > Each guideline SHOULD declare the activities it serves: Triggers solve this. Each guideline declares the activities where it's relevant. An agent about to write tests queries `writing-tests` and gets ~12 guidelines instead of all of them.

4. **triggers-field-in-meta**:
   > A guideline SHOULD declare its triggers in a `triggers` field of its own frontmatter, after `approved-date`, the way one agent host's rules declare their scope in a `paths` frontmatter field and Copilot instruction files in an `applyTo` frontmatter block.

5. **query-union-of-triggers**:
   > An agent MAY query several triggers at once and load the union of the guidelines they return, the same operation as a metadata filter's `in` over a list of values, and as Copilot using every instruction file that applies.

6. **principles-always-loaded**:
   > Principles SHOULD be the always-loaded tier: **Principles** — always loaded into context. Few, universal, load-bearing. These are the foundation that applies to every task.

7. **keep-always-loaded-core-small**:
   > The always-loaded tier SHOULD hold only what every task needs, with anything that applies only to some work moved to the on-demand tier, because whatever is always loaded adds to the context on every turn, a longer always-loaded file reduces adherence, and hosts cap or cut that tier: one host stops adding AGENTS.md files at 32 KiB by default, and another drops skill descriptions past its listing budget, removing the keywords used to match them.

8. **trigger-filtered-on-demand**:
   > Guidelines SHOULD be the on-demand tier: **Trigger-filtered guidelines** — loaded on demand based on current activity. When an agent is about to write tests, it queries `writing-tests` and gets ~12 specific testing guidelines. When it's about to call an API, it queries `api-integration` and gets the relevant networking and security guidelines.

9. **fallback-when-tags-miss**:
   > Trigger-filtered loading SHOULD have a fallback for a task whose triggers miss a guideline it needs, a selection by description over all guidelines beside the set loaded up front, as Cursor's agent-decided rules and agent skill descriptions select, because people tagging from a controlled vocabulary agree with each other only 27.5-39.5% of the time; selection by description under-triggers too, so neither replaces the other.

10. **log-loaded-guidelines**:
   > A loader MAY log which guidelines it loaded for a task, when and why, as an agent host's hook can log which instruction files load, when they load and why.

11. **escalating-checkpoint-pattern**:
   > Checks SHOULD be staged by checkpoint: The most effective usage is graduated — lightweight guardrails during active work, thorough review at natural checkpoints, the pre-commit checklist and the pre-PR audit below.

12. **pre-commit-checklist**:
   > Each commit SHOULD be checked against this set: **Pre-commit checklist** — a small mandatory set (~10 rules) triggered by `pre-commit`. Checked before every commit. Fast, focused, catches common issues.

13. **pre-pr-audit**:
   > A broader set, triggered by `pre-pr`, SHOULD be checked once before a pull request is opened, more thorough than the commit check and covering testing completeness, accessibility and security headers: a slower second stage after the fast commit stage, run at a later checkpoint such as git's pre-push hook, which can block a push, or as a status check GitHub requires to pass before changes reach a protected branch.

14. **check-cost-proportional-to-stakes**:
   > A checkpoint MAY spend on checking in step with what is at stake: The cost of checking is proportional to the stakes of the action.

15. **trigger-index-location**:
   > An agent SHOULD query this one index: The trigger index lives at `cookbook/index/triggers.yaml` (generated by `cookr update`). It lists each guideline by its source folder, relative to `cookbook/`, under each trigger value it declares.

16. **regenerate-index-after-change**:
   > The trigger index MUST be regenerated after any trigger change: After adding or modifying guideline triggers, regenerate it with `cookr update`.

17. **trigger-index-not-hand-edited**:
   > The trigger index MUST NOT be edited by hand: The index is a generated artifact — do not edit it manually.

18. **canonical-values-only**:
   > Every value in a guideline's `triggers` MUST be a value of the canonical trigger table in `guide/introduction/trigger-guide.md`, so a new value is in that table before any guideline uses it: the table is an explicit list in which every value has a definition, so a value outside it is no part of the controlled vocabulary, whose purpose is better precision and recall in finding guidelines.

19. **triggers-from-canonical-taxonomy**:
   > The `triggers` field MUST take its values from one canonical trigger taxonomy, an explicit list kept by the cookbook as its authority, and from no second list.

20. **one-to-five-triggers**:
   > A classified guideline SHOULD carry from one to five triggers, the cap Stack Overflow puts on a question's tags.

21. **order-specific-to-general**:
   > A guideline SHOULD list its triggers in this order: Order triggers from most specific to least specific.

22. **triggers-guideline-only**:
   > The `triggers` field MUST be carried by guidelines only, as this row of the conventions' field table says: | `triggers` | Guideline only | Activity or context tags that make this guideline relevant to an AI agent.

23. **triggers-empty-until-classified**:
   > A guideline whose triggers are not yet chosen MAY carry an empty list: Empty list `[]` if not yet classified.

24. **favour-existing-trigger-values**:
   > An author SHOULD use an existing trigger value whenever one covers the activity, and propose a new one only when the nomination states why no existing value covers it.

25. **add-trigger-to-guide-first**:
   > When no existing trigger value fits, an author SHOULD nominate a new value as a candidate for the canonical table rather than write an unlisted value into a guideline.

26. **editor-reviews-candidate-values**:
   > A candidate trigger value SHOULD be reviewed by the vocabulary's editor, preferably an editorial board, including whether an existing value already covers it, before it is admitted to the table.

27. **canonical-trigger-vocabulary**:
   > The cookbook SHOULD keep its trigger values as a controlled vocabulary built and maintained as ISO 25964-1 recommends for retrieval thesauri (a standard kept compatible with SKOS): an explicit list in which every value has an unambiguous, non-redundant definition, a scope note stating the meaning chosen for it (when it fires), and examples of its use (example guidelines), controlled by defining each value's scope, linking synonyms to one preferred value and telling homographs apart, because a controlled vocabulary improves both precision and recall in searching, as Z39.19 states without citing a study.

28. **trigger-one-meaning-one-label**:
   > Each trigger value MUST have one and only one meaning.

29. **trigger-single-canonical-label**:
   > Each trigger value MUST have no more than one canonical label.

30. **trigger-values-not-redundant**:
   > Two trigger values MUST NOT share a meaning: every value's definition is non-redundant.

31. **trigger-scope-note-per-value**:
   > Each trigger value SHOULD carry, beside its definition of the complete meaning, a scope note saying how its use is limited.

32. **overlapping-values-say-which-applies**:
   > Trigger values whose scopes overlap SHOULD each say in their scope notes which one applies, because when a person cannot say which of two options fits a situation, an agent cannot be expected to do better.

33. **trigger-values-carry-key-terms**:
   > Each trigger value's name and description SHOULD say when it applies in the words of the tasks it serves, chosen on warrant (the language of the guidelines, of the agents and people who use them, and the cookbook's own needs), because until a guideline loads, only that text stands for it in matching.

34. **trigger-change-history**:
   > Each trigger value SHOULD have a history note recording the date it entered the vocabulary.

35. **trigger-change-dated-with-person**:
   > Each addition, modification or deletion of a trigger value SHOULD be recorded with its date and the person responsible for it.

36. **significant-changes-in-history-note**:
   > A significant change to a trigger value's meaning or form SHOULD be recorded in its history note.

37. **administrative-changes-in-change-note**:
   > A fine-grained administrative change to a trigger value MAY be recorded in a change note, apart from its history note.

38. **history-note-records-succession**:
   > A trigger value's history note MAY name the values that preceded or succeeded it.

39. **rename-dated-in-history-note**:
   > When a trigger value is renamed, the date of the rename SHOULD be recorded in its history note.

40. **rename-keeps-old-value-as-alias**:
   > A renamed trigger value's old form SHOULD be kept as an alternative label referring to the new one, so the old value still resolves.

41. **old-value-matched-not-shown**:
   > A renamed value's old form MAY be kept as a hidden label, which search and validation still match without the table displaying it.

42. **one-for-one-retag-automatically**:
   > When a trigger value is renamed or replaced one for one, the guidelines carrying the old value MAY be retagged automatically, as tag synonyms retag posts, instead of by hand.

43. **retire-assesses-impact-and-migrates**:
   > Before a trigger value is changed or retired, the impact of the change on finding the guidelines already tagged with it MUST be considered.

44. **retired-value-marked-retrieval-only**:
   > A retired trigger value that is kept MUST be marked as kept for retrieval only, and the date of that change in its status MUST be recorded in its history note.

45. **retired-value-points-to-successor**:
   > A retired trigger value superseded by a newer value SHOULD carry a cross-reference to its successor.

46. **no-delete-without-replacement**:
   > A trigger value SHOULD NOT be deleted while guidelines still carry it unless they are first retagged under a replacement, since deleting a value without replacement indexing reduces access to those guidelines over time.

47. **vocabulary-periodic-review**:
   > The trigger vocabulary SHOULD be maintained under set policies for periodic review, for adding values and for replacing obsolete ones, since a vocabulary is never finished.

48. **review-tests-the-vocabulary**:
   > Each periodic review of the trigger vocabulary SHOULD test and evaluate it.

49. **review-flags-overused-and-rare-values**:
   > Each periodic review SHOULD count the guidelines carrying each trigger value and treat as a candidate for change or removal every value that the review policy's recorded thresholds mark as overused or as assigned very rarely.

50. **validate-trigger-values-mechanically**:
   > Tooling SHOULD reject a guideline whose `triggers` holds a value outside the canonical table, because nothing else will: SKOS has no way to close a vocabulary's boundary, and an agent host ignores a frontmatter field it does not know without an error.

51. **reject-unparseable-frontmatter**:
   > Tooling SHOULD reject a guideline whose frontmatter does not parse, because an agent host can load a rule whose frontmatter does not parse as if it had no scope.

52. **measure-trigger-selection-with-labelled-tasks**:
   > Trigger selection SHOULD be measured against a test collection of three parts: the guidelines, a set of tasks (a mix that should and should not load a given guideline), and for each task the guidelines it needs, judged against the task and not against the trigger word; little published work tests controlled vocabularies, so the cookbook builds its own set.

53. **task-set-size-reference-point**:
   > The labelled task set's size SHOULD be weighed against the IR rule of thumb that 50 information needs has usually been found a sufficient minimum; the size the cookbook adopts is the owner's to set.

54. **evaluation-before-trigger-text**:
   > The selection evaluation SHOULD be built before the trigger values and scope notes it tests are written.

55. **evaluation-is-source-of-truth**:
   > Whether trigger selection works SHOULD be judged by the selection evaluation, as its source of truth.

56. **hold-out-part-of-task-set**:
   > Part of the labelled task set SHOULD be held out from any tuning of trigger values or scope notes.

57. **repeat-runs-for-a-rate**:
   > Each task MAY be run several times to get a selection rate.

58. **report-recall-and-precision**:
   > A selection evaluation SHOULD report recall (whether every guideline a task needs was loaded) and precision (whether only guidelines it needs were loaded), or the failure rate 1 minus recall@k in place of recall.

59. **tune-recall-first**:
   > Tuning trigger selection SHOULD raise recall first and then improve precision, because the two usually move in opposite directions.

The devteam's text adds no rule: the area has no speciality (`reference.json`
is `[]`), so no speciality sentence is quoted under this topic.

## What to look for that no rule covers

For example (each only if the research finds it): a fallback when no trigger matches; how many triggers a guideline carries
(a value no source may fix); a trigger vocabulary's own version.
