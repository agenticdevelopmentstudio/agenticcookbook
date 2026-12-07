
This part is informative: it describes one way to keep the rules above.

### Saying a section has nothing to say

A required section with nothing to say keeps its heading and one line, such as "This component has no user interface, so it has no accessibility requirements of its own." A platform with nothing to add gets one line under Platform Notes, such as "tvOS: no additional considerations." A rendered form, such as a compiled skill, may drop the empty section; the source keeps it, so a reader can tell "nothing to say" from "forgotten".

### Giving target sizes per platform

Each platform publishes its own figures, so one number for all is wrong on at least one of them:

| Platform | Minimum target |
|----------|----------------|
| iOS, iPadOS, macOS, tvOS, watchOS | the default and minimum control sizes Apple gives for that platform; a button hit region of at least 44x44 pt |
| visionOS | a button hit region of at least 60x60 pt |
| Android | 48x48 dp |
| Windows | a 7.5 mm square (40x40 px at 135 PPI and 1.0x scale) |
| Web | 24x24 CSS px at WCAG 2.2 Level AA; 44x44 CSS px at Level AAA |

### Checking the structure with a tool

A heading-structure rule such as markdownlint's MD043 holds a set of files to one list of headings, with wildcards for optional runs, and reports a file whose headings differ. A custom markdownlint rule or a Vale `occurrence` or `script` check can count sections or look for a missing one. A JSON Schema with `required` and `prefixItems` can check frontmatter fields and an ordered section list once they are extracted.

