
This part is informative: the examples below show the rules applied, and the text inside them is sample text.

A behavioral requirement, named, with its level stated by a keyword:

```markdown
- **ordered-list**: The control MUST keep its messages in the order they arrived.
```

A test vector that names the requirement it checks and pairs an input with its expected outcome:

```markdown
| ID | Requirements | Input | Expected |
|----|--------------|-------|----------|
| tv-01 | ordered-list | three messages arrive in order | they are shown in arrival order: passed |
| tv-02 | ordered-list | the list is empty | inapplicable |
```

The test vectors below give their IDs in another form the team's `test-vector-id-format` might set.

Conformance test vectors with all three outcomes for one requirement:

```markdown
| ID | Requirements | Input | Expected |
|----|--------------|-------|----------|
| toggle-001 | must-announce-state | A screen reader focuses the toggle while it is on | "On" is announced: passed |
| toggle-002 | must-announce-state | A screen reader focuses the toggle while it is off | The toggle announces nothing when focused: failed |
| toggle-003 | must-announce-state | The toggle is hidden from the accessibility tree by its container | inapplicable |
```

A States table for a toggle that can be hovered and selected, where the team's `component-state-rows` lists those states:

```markdown
| State | Appearance change |
|-------|-------------------|
| Default | Track grey, thumb left |
| Hover | Track one step darker |
| Pressed | Thumb grows 10% |
| Selected | Track accent color, thumb right |
| Disabled | 40% opacity, no hover or press |
| Focused | 2pt focus ring outside the track |
```

An Accessibility Options section:

```markdown
| Option | Behavior |
|--------|----------|
| Reduce Motion | The thumb moves without animation |
| Increase Contrast | The track uses the high-contrast palette |
| Differentiate Without Color | The on state also shows a check mark in the thumb |
| Dynamic Type | The label grows with the person's text size |
```

A Localization section:

```markdown
| String Key | Default (en) | Context |
|------------|--------------|---------|
| `toggle.label.notifications` | Notifications | Label beside the toggle on the settings screen |
```

A Feature Flags section, in the template's table, each flag with its key and its default:

```markdown
| Flag Key | Default | Description |
|----------|---------|-------------|
| `{{app_prefix}}.component_name` | `true` | Enables this component |
```

A Logging section, in the template's line:

```markdown
Subsystem: `{{bundle_id}}` | Category: `ComponentName`
```

A Privacy section for a component that collects nothing:

```markdown
## Privacy

- **Data collected**: None
- **Storage**: None
- **Transmission**: No data leaves the device
- **Retention**: None
- **Encryption in transit**: Not applicable: nothing is transmitted
```

Event names that Firebase Analytics accepts:

```markdown
| Event | Properties | When |
|-------|------------|------|
| `toggle_viewed` | `{}` | Component appears on screen |
| `toggle_changed` | `{ value: boolean }` | User changes the toggle |
```

A name such as `chat_message_sent` fits too; `chat.message.sent` does not, since a dot is not allowed.

A Design Decisions entry with its status, in the template's form, where pending stands for proposed:

```markdown
**Decision**: The toggle animates its thumb over 150 ms.
**Rationale**: Matches the platform switch.
**Approved**: pending
```

