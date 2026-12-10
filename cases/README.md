# Cases

One JSON file per case, named `<id>.json`, following
[`schemas/case.v1.schema.json`](../schemas/case.v1.schema.json).

A case states one claim, says how it bears on a thread, and records how far the
claim has been checked. Almost everything here starts at `recalled`, which means
nobody has opened a source yet. The `leads` are places to look, not citations.
See [METHOD.md](../METHOD.md) section 2 for the ladder and
[INDEX.md](../INDEX.md) for the cases listed by thread.

After editing, run `python3 -I -B tools/oldways.py fmt` and then `build`.
