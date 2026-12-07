
This part is informative: it shows one way to write a principle that keeps the rules.

- Start from the frontmatter block in `guide/introduction/conventions.md`, set `type: principle`, and write a `summary` that names the principle's subject and the decisions it applies to.
- Give the principle one title and no other level-1 heading. This cookbook's own format is the one recorded exception to `pf-single-title`: `guide/introduction/conventions.md` puts an H1 in the intro part, written as the frontmatter `title` word for word, and the `/lint-artifact` frontmatter check FM-11 checks that the two match. markdownlint MD025 treats a front-matter title and a later H1 as two titles, so a principle in this format does not keep `pf-single-title`, and the conventions are the recorded reason. Whether the conventions change is the owner's to decide (research Q12).
- Write the statement first, as the paragraph a reader who stops there still acts on, its most important point leading. Put the reason the principle holds in it or in the bullet it explains.
- Write each bullet in the team's `bullet-sentence-form` (in this cookbook, a full sentence) naming a concrete action, most important first. When a bullet needs a procedure, a table or a worked case, link the guideline that holds it instead of copying it in.
- Before adding a bullet, run the task without it and note the failure or missing context it answers. Leave out common conventions the agent knows and anything a linter already checks.
- Use one term for each concept, drop anything tied to a date or a soon-to-change version, and check that no bullet contradicts another or an instruction loaded with it.
- When the principle loads on every task, count it with the others that do, not alone, and measure that total against the hosts' own limits.
- Let tools decide what they can: run `cookr validate` for the frontmatter, the type, the roles and the citations, and a markdownlint or Vale rule for headings and counts. Keep the reviewer for whether the statement leads with the most important point and whether the bullets are actionable.
- For a roled principle, give every part but the intro and the history one role with `cookr roles set`, then run `cookr roles check` to confirm the census of roled parts and that every rule has its build line.
- Record each new version with `cookr bump <folder> --summary "<what changed>"`, which adds a dated entry to the change history.

