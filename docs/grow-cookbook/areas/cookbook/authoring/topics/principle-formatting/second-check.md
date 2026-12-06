## markdownlint-md025-front-matter-title
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: MD025 says a front-matter title property is treated as a top-level heading and any later top-level heading is reported. The `front_matter_title` parameter changes this, or turns it off with "".

## markdownlint-md025-single-title
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The rationale goes on to say "there can not be more than one title for the document", and the rule reports multiple top-level headings.

## google-unique-h1
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It appears under "Title phrasing" on the Google headings page; the only difference is code formatting around "h1".

## ms-lead-with-most-important
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It appears under the "Get to the point fast" tip.

## nng-most-important-first-two-paragraphs
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is the first item in the article's list of simple tips against the F-shaped pattern.

## google-heading-followed-by-content
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It comes right after "Don't use empty headings", and the example given is an h1 immediately followed by an h3.

## ms-list-consistent-structure
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The example given is that each item should be a noun, or a phrase that starts with a verb.

## google-list-parallel
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It appears under the "Parallel syntax" heading, including the "if possible" qualifier that the claim keeps.

## ms-list-periods-complete-sentences
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The punctuation rule assumes list items may be fragments, and the page's examples include fragment items such as "Original Surface Pro".

## claude-md-add-triggers-include-teammate
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is one of four bullets under "When to add to CLAUDE.md". The others are the repeated mistake, a code-review catch and a correction you keep retyping.

## skills-identify-gaps
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is step 1, "Identify gaps", of the evaluation-driven development list.

## claude-md-add-when-same-mistake
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is the first bullet under "add to it when:".

## rules-add-on-repeated-mistake
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The quote is on the Grok Build rules page, which was reached by redirect from the Cursor docs; the page still says "tag @cursor", so "Cursor-style" fits.

## ms-be-brief
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It appears under the "Be brief" tip, and no length figure is given.

## claude-md-under-200-lines
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is the "Size:" bullet on the memory page.

## skills-body-under-500-lines
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The next sentence is "Split content into separate files when approaching this limit."

## rules-under-500-lines
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is the first bullet under the rules page's best practices.

## adr-one-or-two-pages
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: Nygard gives the bound in pages only, with no line count.

## humanlayer-under-300-lines
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source adds "At HumanLayer, our root CLAUDE.md file is less than sixty lines", which matches the claim.

## keepachangelog-entry-per-version
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is listed among the "Guiding Principles".

## keepachangelog-date-displayed
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It is listed among the "Guiding Principles".

## markdownlint-md043-required-headings
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source adds that the rule "can be used to enforce a standard heading structure for a set of files". The change-history example is the claim's own application of that.

## skills-consistent-naming
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The next sentence is "Consider using gerund form...", which presents gerunds as a suggestion, not a requirement.

## claude-md-contradictions
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source goes on to tell authors to review their CLAUDE.md files and rules periodically "to remove outdated or conflicting instructions".

## skills-consistent-terminology
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It comes after "Choose one term and use it throughout the Skill" and its good and bad examples.

## skills-no-time-sensitive
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It appears under "Avoid time-sensitive information", and the page's good example uses an "Old patterns" section for legacy detail.

## skills-evaluations-first
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The next sentence is "This ensures your Skill solves real problems rather than documenting imagined ones."

## claude-code-deterministic-enforcement
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: The source continues: "CLAUDE.md is for guidelines, and Claude is allowed to decide a guideline doesn't apply."

## claude-code-important-wont-fix
- quote-found: yes
- supports-claim: partly
- citation 1: holds-quote
- result: refuted
- note: The quote supports the two causes, but the claim's "emphasis will not fix it" is stronger than the source. The source says "adding IMPORTANT probably won't fix it", and the line that does not belong in the file belongs "in a hook".
- correction: refuted (quote-found yes, supports-claim partly); trust 80 -> 60; a rule citing it cannot carry MUST

## skills-references-one-level-deep
- quote-found: yes
- supports-claim: yes
- citation 1: holds-quote
- result: confirmed
- note: It appears under "Keep references one level deep from SKILL.md". The source gives the reason that Claude may partially read nested references, for example with head -100.
