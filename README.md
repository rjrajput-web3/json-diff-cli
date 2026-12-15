# json-diff-cli

Compare two JSON files and report what was added, removed, or changed, path by path. Stdlib-only Python, no dependencies.

Useful when a config or API response changes and a plain text diff is too noisy to read: key order does not matter, and every line names the exact path that changed.

## How to run

```bash
python3 json_diff.py OLD.json NEW.json
```

Exit codes: `0` identical, `1` differences found, `2` error (missing file, invalid JSON, wrong arguments). That makes it easy to drop into a script or CI step.

## Example

With the included `old.json` and `new.json`:

```bash
$ python3 json_diff.py old.json new.json
removed $.legacy: true
added $.timeout: 30
changed $.retries: 3 -> 5
changed $.tags[1]: "b" -> "c"
added $.tags[2]: "d"
5 difference(s)
```

Comparing a file with itself prints `0 difference(s)` and exits `0`.
