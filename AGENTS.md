# Working rules

For AI agents, and for people who want the short version. The full method is
in [METHOD.md](METHOD.md). The governing protocol is the
[Aletheia method](https://github.com/Foundation-0/aletheia/blob/main/AGENTS.md).

## What this repository is

A registry of claims about lost knowledge and missed patterns, seeded from a
language model's recall. The job is to check the claims and test the patterns.
The danger is producing confident prose about things nobody has verified.

## Rules

1. **Never raise a case above `recalled` unless you have the source open.**
   `sourced` means you read the passage in this session and recorded where it
   is. If you could not open it, the case stays where it was.
2. **Never invent a locator, a quotation or a reference.** A lead you remember
   is a lead. Write it as one, with `checked: false`.
3. **Do not edit [ORIGIN.md](ORIGIN.md).** It is the frozen baseline. Fix
   errors in the case records and log them.
4. **Log every correction with its kind.** When a source changes a number, a
   date, an attribution or the headline claim, add it to the case's
   `corrections` and to the audit entry. That log is data.
5. **Look for the counter-case first.** For any thread you work on, add at
   least one case that cuts against it for every few that support it.
6. **Do not sample from memory.** Memory returns the famous examples. If a
   question is about how often something happens, fix the list from an outside
   source before looking at outcomes.
7. **Read old sources in their own terms** before matching them to modern
   ideas.
8. **Do not claim a cross-field equivalence from shared words.** Write the map,
   or call it an analogy.
9. **Everything is `N0` until a full-text prior-art search says otherwise.**
   Expect to find that someone has said it already, and record who.
10. **Append to [`verification/AUDIT_LOG.md`](verification/AUDIT_LOG.md); never
    rewrite it.** A failed check is logged like a successful one.

## Before every commit

```bash
python3 -I -B tools/oldways.py fmt
python3 -I -B tools/oldways.py build
python3 -I -B tools/oldways.py check
python3 -I -B tools/test_oldways.py
```

Do not hand-edit `INDEX.md`, `HYPOTHESES.md` or the generated block in a thread
page. Change the records and rebuild.

## What needs a person

Thread [V1](threads/V1-vantage/README.md) lists work a model cannot do from
text: asking people who hold craft or oral knowledge what is missing, and
seeding cases from sources that are not digitised or not in English. Flag such
work; do not simulate it.
