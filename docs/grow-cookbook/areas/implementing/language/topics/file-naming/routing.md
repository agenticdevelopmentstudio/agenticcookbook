# Routing: file-naming

The rules of the shared cookbook's guideline `rule-ownership-and-strength` settled these; write them as routed. Old text is an input, never evidence: no rule cites a prior claim.

## Replace

none

## Leave out

none

## Slots

- **should-choose-a-file-name-style** (slot `file-name-style`): declare `file-name-style` in `## Slots` and write the rule naming it; no source fixes its value, so the team's lens sets it.
  - from: Google's C++ guide allows underscores or dashes in file names, tells the author to follow the project's convention, and prefers the underscore only where there is no local pattern. (Google; claim `cpp-follow-project-file-convention`)
  - from: Google's JavaScript guide allows lowercase names with underscores or dashes and tells the author to follow the project's convention. (Google; claim `js-follow-project-file-convention`)
  - from: Google's documentation guide recommends lowercase names with hyphens, so that files are easier to find and search engines read the words. (Google for Developers; claim `google-docs-lowercase-hyphens`)
  - from: Google's documentation guide recommends lowercase file and directory names, with exceptions for consistency. (Google for Developers; claim `google-docs-lowercase-names`)
  - from: WordPress's documentation guide recommends lowercase file, folder and directory names, separated by hyphens. (WordPress.org; claim `wordpress-lowercase-names`)
  - from: Google's TypeScript guide uses snake_case file names, where Angular, also from Google, uses hyphens. (Google; claim `google-ts-files-snake-case`)
  - from: Angular's style guide separates words in a file name with hyphens. (angular.dev; claim `angular-hyphenated-file-names`)
  - from: eslint-plugin-unicorn's filename-case rule checks the case of file and directory names, with kebab-case as its default and the case, the directories and ignored names configurable. (sindresorhus/eslint-plugin-unicorn repository; claim `unicorn-filename-case`)
  - from: Biome's useFilenamingConvention rule is off until enabled, and by default accepts camelCase, kebab-case, snake_case or the name of an export, so it does not hold a repository to one style until configured. (biomejs.dev; claim `biome-filenaming-convention`)

## Merge

Two or more rules of this guideline that require the same practice are written as one rule, at the lowest strength among them; where one carves out a narrower case, the narrower carve-out binds. Each merged-away name goes in `renames.json`, mapping to the survivor (rule 8). `rule_merges.py` checks the strength.

## Deduped questions

none
