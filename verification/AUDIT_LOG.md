# Audit log

The permanent record of every check that changed the standing of a case or a
hypothesis. Entries are appended and never edited or removed. A failed or
falsified check is logged the same way as a successful one.

The registry checker reads the entry headings. A case or hypothesis may cite an
audit id only if a heading for it exists here.

## Format

Each entry is a second-level heading whose text starts with the id, followed by
the fields below. Ids run `AUDIT-001`, `AUDIT-002`, and so on, without gaps.

```text
(heading)  AUDIT-001 — <case or hypothesis id>: <one-line result>

- Date: YYYY-MM-DD
- Checker: who did the check, and whether they also wrote the record
- Subject: the case or hypothesis id
- Change: recalled -> sourced, untested -> preregistered, and so on
- Sources opened: each with a locator (page, section, DOI or stable URL)
- Method: what was compared with what
- Result: what held, what did not
- Corrections: each with its kind (headline, number, date, attribution, other)
- Open: what this check did not settle
```

A pre-registration entry also fixes the data to be used, the test, the
comparison and the decision rule, and is logged before the data are inspected.

## Entries

None yet. The seed commit is all recalled material. The first entries should
come from the random draw described in hypothesis H-V1-02.
