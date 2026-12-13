
This part is informative: it gives one way to keep the rules with this cookbook's tools.

- Start from the frontmatter block in `guide/introduction/conventions.md`, and write a `summary` that says what the principle covers and when it applies.
- Write the principle's one title as the front-matter `title`, use no `# Title` H1 and no other level-1 heading anywhere in the body, and leave markdownlint MD025 at its default, which reports any H1 after a front-matter title. Owner ruling Q12 has the research govern here: where the cookbook's conventions still ask for an H1 matching the `title`, the conventions change to match this guideline.
- Write the statement first, as the paragraph a reader who stops there still acts on, and give the reason the principle holds in it or in the bullet it explains.
- Write each bullet in the team's `bullet-sentence-form` as a concrete action, most important first. When a bullet needs a procedure, a table or a worked case, link the guideline that holds it directly instead of copying it in.
- Before adding a bullet, run the agent without it and note what it gets wrong or lacks. Leave out conventions the agent already follows and anything a linter checks.
- When the principle loads on every task, count it with every other always-loaded file and weigh that total against the hosts' limits, and keep its body within the team's `principle-body-line-cap`.
- Let tools decide what they can: `cookbook-project check` for the frontmatter, the roles and the citations, and a markdownlint or Vale rule for headings, the title and counts. Keep the reviewer for whether the statement holds the core idea, leading with the main point, and whether the bullets are actionable.
- For a roled principle, give every part but the intro and the change history one role with `cookbook-project principles roles set`, then run `cookbook-project principles roles check` to confirm the census of roled parts and the four skills it compiles to, and that every rule has its build line.
- Record each new version with `cookbook-project principles bump <folder> --summary "<what changed>"`, which adds a dated entry to the change history, newest first.

