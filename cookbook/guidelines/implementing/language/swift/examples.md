
This section is informative; the code illustrates the rules and is not a required form.

An absence as an optional, an early exit, and an enum of related failures:

```swift
enum ConfigError: Error {
    case missingKey(String)
    case notANumber(String)
}

// A single obvious failure: the key is not there.
func index(of key: String, in keys: [String]) -> Int? {
    keys.firstIndex(of: key)
}

// Two related failures the caller may tell apart.
func port(in settings: [String: String]) throws -> Int {
    guard let text = settings["port"] else { throw ConfigError.missingKey("port") }
    guard let port = Int(text) else { throw ConfigError.notANumber(text) }
    return port
}
```

A force unwrap that stays, with its invariant, and an unrecoverable condition the code detects:

```swift
import Foundation

// Invariant: the literal is a valid URL, so nil here is a typing mistake.
let supportPage = URL(string: "https://example.com/support")!

func day(at index: Int) -> String {
    let days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    precondition(days.indices.contains(index), "day index out of range")
    return days[index]
}
```

A public type whose members are marked one by one, and a conditional conformance in an extension:

```swift
public struct Box<Content> {
    public let content: Content
    var openCount = 0            // internal: not part of the interface

    public init(content: Content) { self.content = content }
}

extension Box: Equatable where Content: Equatable {}
```

