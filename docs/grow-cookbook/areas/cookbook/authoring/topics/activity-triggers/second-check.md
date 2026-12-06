## git-pre-commit-aborts
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: githooks says pre-commit "is invoked before obtaining the proposed commit log message and making a commit", followed by the quoted sentence word for word.

## fowler-keep-build-fast
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence appears word for word, followed by "Most of our modern projects achieve this."

## fowler-two-stage-pipeline
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote describes only the fast first stage. The slower second stage that "hit[s] a real database and involve[s] more end-to-end behavior" and "might take a couple of hours" is in the sentences that follow it in the source, not in the quote. The claim is true of the article, but the quote alone backs only half of it.
- correction: refuted (quote-found yes, supports-claim partly); trust 66 -> 46; a rule citing it cannot carry MUST

## z3919-nominate-candidate-term
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Section 11.3.1.1 is word for word and uses "should" (a recommendation). The claim's "rather than use one outside the vocabulary" is a fair paraphrase of nominating when no term fits.

## z3919-candidates-not-admitted
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Section 11.4.5 (Candidate terms) is word for word, and it is a "should" requirement on the management system.

## z3919-editor-reviews-candidates
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Section 11.3.1.1 continues word for word into decision (a), which asks whether an existing term already covers the new one.

## so-five-tags-max
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The help/tagging page has the sentence word for word.

## cursor-focused-scoped
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The line opens the "Best practices" list on the Grok Build Rules page. That page's project rules live in .cursor/rules as .mdc files, which is why the claim says "Cursor/Grok Build". Cursor's own rules docs would be the direct source for the Cursor half.

## skill-creator-near-misses
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The line is word for word in skill-creator's SKILL.md (I read the same file through raw.githubusercontent.com).

## codex-skills-should-and-should-not
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The line is in the manual SKILL.md template on the Build skills page, whose body reads "Skill instructions for ChatGPT or Codex to follow", so it applies to Codex.

## z3919-candidate-marked
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Section 11.1.6 reads "These terms should be marked by a special symbol or phrase in the term record", and "these terms" means candidate (provisional) terms.

## z3919-indexing-experiments
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is word for word in the evaluation guidance, just before section 11.3 Maintenance.

## soler-monreal-range
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is word for word, and the paper repeats the ~10% to 60% range later, citing prior studies from Lancaster 1968 to Kipp 2009.

## so-synonyms-from-observed-usage
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The 2010 post says any proposed synonym "must already exist as a tag on at least one question", then gives the quoted sentence word for word.

## furnas-unlimited-aliasing
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: I rebuilt the OpenAlex abstract from its inverted index, and the sentence matches word for word.

## furnas-vocabulary-problem
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The rebuilt abstract matches word for word and says they "studied spontaneous word choice for objects in five application-related domains", which backs the claim's "five domains".

## cc-skills-plugin-eval
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is word for word in the skills docs. The only difference is that `tool_used: Skill` grader is a markdown link to the plugin-evals page, which is formatting.

## skill-creator-split-and-repeat
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The sentence is word for word in SKILL.md. It goes on: "re-evaluates each new description on both train and test, iterating up to 5 times."

## cursor-under-500-lines
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The item is word for word in the Grok Build Rules "Best practices" list. The Cursor link is the same as for cursor-focused-scoped: this host's project rules live in .cursor/rules.

## cursor-split-large-rules
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The item is word for word in the same "Best practices" list.

## cc-memory-size-200
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is word for word in the "My CLAUDE.md is too large" troubleshooting section. Earlier, the same page says "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence", which matches the claim more exactly.
