
This section is informative; the snippets below illustrate signs a reviewer looks for and are not a required form.

A secret behind a public prefix, inlined into the browser bundle (Next.js):

```ts
// Flagged: NEXT_PUBLIC_ values are inlined into the JavaScript sent to the browser.
const supabase = createClient(url, process.env.NEXT_PUBLIC_SUPABASE_SERVICE_ROLE_KEY!);

// Allowed: the publishable key is designed to be public and reaches only what RLS allows; the secret key stays in server code.
const supabase = createClient(url, process.env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY!);
```

An access check that only the client enforces:

```js
// Flagged: anyone can call the API without going through this check.
if (user.role === "admin") { showDeleteButton(); }

// The server checks the caller on every request and denies by default.
app.delete("/api/posts/:id", requireRole("admin"), deletePost);
```

A query built by concatenation, and its parameterized form (Python):

```python
# Flagged: the untrusted value becomes part of the SQL text.
cur.execute(f"SELECT * FROM users WHERE email = '{email}'")

# The value is passed as a parameter.
cur.execute("SELECT * FROM users WHERE email = %s", (email,))
```

A table left open, and RLS turned on (Supabase SQL):

```sql
-- Flagged: with RLS off, the publishable key reads and writes every row.
create table profiles (id uuid primary key, email text);

alter table profiles enable row level security;
create policy "own profile" on profiles for select using (auth.uid() = id);
```

A swallowed error and a test that asserts nothing (JavaScript):

```js
// Flagged: the failure disappears.
try { await saveOrder(order); } catch (e) {}

// Flagged: the test runs the code but checks nothing about its result.
test("saves order", async () => { await saveOrder(order); });
```

