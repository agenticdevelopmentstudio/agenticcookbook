
This part is informative: the examples below show the rules applied, and the text inside them is sample text.

A behavioral requirement, named, with its level stated by a keyword:

```markdown
- **ordered-list**: The control MUST keep its messages in the order they arrived.
```

A test vector that names the requirement it checks and pairs an input with its expected outcome:

```markdown
| ID | Requirement | Input | Expected |
|----|-------------|-------|----------|
| tv-01 | ordered-list | three messages arrive in order | they are shown in arrival order (passed) |
| tv-02 | ordered-list | the list is empty | inapplicable |
```

A Privacy section for a component that collects nothing:

```markdown
## Privacy

This component collects no data: nothing leaves the device.
```

Analytics event names that fit Firebase and Google Analytics, and one that does not:

```markdown
- `chat_message_sent` fits.
- `chat.message.sent` does not: a dot is not allowed.
```

