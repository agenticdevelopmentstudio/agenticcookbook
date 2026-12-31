
This section is informative: it shows how the rules above answer the usual questions of placement, in the order they come up.

1. Name the file for the main type. A small helper type or a delegate protocol can sit beside it, where `fileprivate` still reaches it.
2. Put the type's stored instance properties and their observers in the declaration, and for a class also its designated initializers, its deinitializer and any member a subclass overrides.
3. For each conformance, look first at what the language fixes:

| Conformance or member | Where it goes |
|---|---|
| Conditional, such as `Box: Equatable where T: Equatable` | An extension |
| Synthesized `Equatable` or `Hashable` | The type's file, on the type or in an extension |
| Checked `Sendable` | The type's file, on the type or in an extension |
| An initializer the protocol requires of a non-final class | The class definition, marked `required` |
| `@objc` members of a generic class | The class |
| Another module's type to another module's protocol | Avoided, since a second module may declare the same one |
| Any other conformance of your own type | One of the two places the sources recommend |

4. An extension in another file sees the type's `internal` members, not its `private` ones, so an extension that needs a `private` member stays in the type's file.

