
This part is informative: it shows one way to write a principle that keeps the rules.

- Start from the frontmatter block in `guide/introduction/conventions.md`, set `type: principle`, and write a `summary` that names the idea and the decisions it applies to.
- Give the principle one title, and use no other level-1 heading anywhere in the body. In this cookbook the intro part carries an H1 written as the frontmatter `title`, word for word: `guide/introduction/conventions.md` puts the H1 in the intro part, and the `/lint-artifact` frontmatter check FM-11 checks that it matches. markdownlint MD025 counts a front-matter `title` and a later H1 as two titles, so neither the source folder nor the compiled doc keeps `pf-single-title`, and that is the stated reason this cookbook does not keep the rule.
- Write the statement first, the principle's core idea, typically in one to three (1-3) sentences, as the paragraph a reader who stops there still acts on. Put the reason the principle holds in it or in the bullet it explains.
- Write each bullet in the team's `bullet-sentence-form` (in this cookbook, a full sentence) naming a concrete action, most important first. When a bullet needs a procedure, a table or a worked case, link the guideline that holds it instead of copying it in.
- Before adding a bullet, ask whether the agent already gets this right without it: run the task without the bullet and note the failure or missing context it answers. Leave out common conventions the agent knows and anything a linter already checks.
- Use one term for each concept, drop anything tied to a date or a soon-to-change version, and check that no bullet contradicts another or an instruction loaded with it.
- When the principle loads on every task, count it with the others that do, not alone, and measure that total against the hosts' own limits.
- Let tools decide what they can: run `cookr validate` for the frontmatter, the type, the roles and the citations, and a markdownlint or Vale rule for headings and counts. Keep the reviewer for whether the statement holds the core idea and whether the bullets are actionable.
- For a roled principle, give every part but the intro and the history one role with `cookr roles set`, then run `cookr roles check` to confirm the census and the four skills. In this cookbook a principle's skills are named `principle-t` and `reviewing-principle-t` for `principles/t`.
- In this cookbook the change history is the last section, a `## Change History` table with the columns Version, Date, Author and Summary. Record each new version with `cookr bump <folder> --summary "<what changed>"`, which adds the dated row to the Change History.

