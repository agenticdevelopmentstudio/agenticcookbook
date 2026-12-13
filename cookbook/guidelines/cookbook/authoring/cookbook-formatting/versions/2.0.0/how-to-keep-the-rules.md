
This part is informative: it shows one way to check a manifest and its schema so the rules are kept.

Check a manifest in this order; each step assumes the one before it passed.

1. **Read the bytes.** Refuse a file that begins with the UTF-8 byte order mark (`EF BB BF`), then decode it as UTF-8 (`manifest-is-utf8-without-bom`).
2. **Parse the JSON.** Refuse text that is not JSON (`cf-valid-json`) and an object that repeats a member name (`no-duplicate-member-names`): a parser that keeps the last duplicate hides the first from the schema.
3. **Validate against the schema.** Collect every error, each with the path to the member it is about (`cf-schema-valid`, `report-every-error`). Either turn format assertion on or give each `format` field a `pattern` as well (`enable-format-assertion`).
4. **Run the checks a schema cannot make, in code** (`semantic-checks-in-code`): each `spec` resolves against the cookbook directory, and every relative path (`spec`, each resource's `path`, each context entry's `path`) stays inside it once canonicalized (`spec-paths-are-relative`, `relative-paths-stay-inside-the-cookbook`), and `depends-on` has no cycle (`cf-no-circular-deps`).

Check the schema itself before it checks anything (`validate-the-schema-strictly`): python-jsonschema's `Draft202012Validator.check_schema` validates it against its meta-schema but accepts an unknown keyword, so compile it as well with Ajv in strict mode (`ajv compile --strict=true`, or `new Ajv({strict: true})`), which refuses one. Then run it over positive and negative test manifests (`schema-has-positive-and-negative-tests`).

In Python, with python-jsonschema and the standard library's `graphlib`, for a schema already checked as above:

```python
import json
from graphlib import CycleError, TopologicalSorter
from pathlib import Path

from jsonschema import Draft202012Validator


def _unique_members(pairs):
    names = [name for name, _ in pairs]
    repeated = sorted({name for name in names if names.count(name) > 1})
    if repeated:
        raise ValueError(f"duplicate member names: {', '.join(repeated)}")
    return dict(pairs)


def schema_errors(manifest: Path, schema: dict) -> list[str]:
    raw = manifest.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        return [f"{manifest}: begins with a byte order mark"]
    try:
        data = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique_members)
    except (UnicodeDecodeError, ValueError) as error:  # not UTF-8, not JSON, or a repeated name
        return [f"{manifest}: {error}"]
    # One way to keep enable-format-assertion; a `pattern` beside each `format` is the other.
    validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
    return [
        f"{manifest}: /{'/'.join(str(p) for p in error.absolute_path)}: {error.message}"
        for error in validator.iter_errors(data)
    ]


def path_inside(cookbook_dir: Path, relative: str) -> bool:
    target = (cookbook_dir / relative).resolve()
    return target.is_relative_to(cookbook_dir.resolve())


def depends_on_cycle(graph: dict[str, list[str]]) -> list[str] | None:
    """graph maps each element's dot-path to its depends-on list."""
    try:
        tuple(TopologicalSorter(graph).static_order())
    except CycleError as error:
        return error.args[1]  # the nodes on the cycle, the first and last the same
    return None
```

