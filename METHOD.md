# Method

How a remembered claim becomes a checked one, and how a suggestive pattern
becomes a tested one. The method is the
[Aletheia method](https://github.com/Foundation-0/aletheia) applied to
historical and cross-field claims. Section 6 says how the two line up.

## 1. Three kinds of record

| Record | Where | What it holds |
|---|---|---|
| Thread | `threads/threads.json` and `threads/<dir>/README.md` | One line of inquiry: a loss mechanism (L), a cross-field pattern (P) or the vantage audit (V). |
| Case | `cases/<id>.json` | One historical or scientific claim that bears on a thread, with how far it has been checked. |
| Hypothesis | `hypotheses/<id>.json` | One testable statement attached to a thread, with a prediction, a falsifier and a control. |

Records are JSON so that a checker with no dependencies can read them.
`INDEX.md`, `HYPOTHESES.md` and the marked block at the foot of each thread
page are generated from the records by `tools/oldways.py build`.

## 2. The evidence ladder for cases

| Status | Meaning | What the checker requires |
|---|---|---|
| `recalled` | Stated from memory, by a model or a person. No source opened. | Nothing. |
| `sourced` | A lead was opened and the claim's wording was checked against it. | A lead with `checked: true` and a `locator`. |
| `verified` | A second, independent source agrees, and someone other than the recorder checked. | Two checked leads, one of them primary or scholarly, and an audit entry. |
| `contested` | Credible sources disagree. The caveats say how. | An audit entry and a caveat. |
| `retracted` | The claim as worded was wrong. The record stays, with the reason. | An audit entry and a caveat. |

Three points about leads:

- A lead is a place to look. It becomes a citation only when someone has read
  the passage and recorded where it is.
- Recalled leads can be wrong in every part: author, title, year, even
  existence. Do not copy one into any other document as a reference.
- When sourcing changes a claim, add an entry under `corrections` with its
  kind (`headline`, `number`, `date`, `attribution` or `other`). Those entries
  are the data for H-V1-02.

`confidence` is the recorder's guess at whether the claim as worded will
survive sourcing. `role` says how the case bears on its first-listed thread:
`supports`, `cuts_against` or `ambiguous`.

## 3. The status ladder for hypotheses

| Status | Meaning |
|---|---|
| `untested` | Stated, with a falsifier. No test designed. |
| `preregistered` | The data, test, comparison and decision rule are fixed and logged before the data are inspected. |
| `supported` | A pre-registered test came out as predicted. |
| `weakened` | A test came out against it in part, or it survived only in a narrower form. Say which. |
| `falsified` | The stated falsifier was observed. |
| `retired` | Withdrawn without a test: ill-posed, duplicated or absorbed into another. Say why. |

Every status other than `untested` needs an audit entry. Exploratory analysis
is welcome and does not move a status.

Novelty follows Aletheia's Law 4. Every hypothesis starts at `N0`, meaning
nothing new is claimed. Most of what is here has been seen before by someone
inside one field, and the `prior_art` list is where to start reading. Moving to
`N1` or `N2` needs a full-text prior-art search and an audit entry. A title
remembered from somewhere does not count.

## 4. Guards

These are the ways this subject fools people.

1. **Recall is not evidence.** The seed came from a language model's memory.
   Treat it as a list of things to check.
2. **Every thread carries its counter-cases.** The checker fails a thread that
   has no primary case marked `cuts_against` or `ambiguous`. Old is not wise.
   Bloodletting lasted two thousand years.
3. **Fixed samples, not remembered ones.** Memory supplies the famous successes.
   A test draws its cases by a rule stated in advance from a source that was
   not chosen for its outcomes, and it reports the denominator.
4. **Run the null.** With enough stories and enough freedom of reading, any
   pattern can be found. Before counting a match, ask how often a shuffled or
   arbitrary pairing would match as well.
5. **Own terms first.** Read an old text for what it says in its own concepts
   before mapping it onto a modern one. 'Babylonian calculus' and 'ancient
   steam engine' are warnings.
6. **Independence is argued, not assumed.** Two traditions that agree may have
   been in contact, or may be rendered alike by one translator. Say why not.
7. **A map, or it is an analogy.** A cross-field equivalence is an explicit
   mapping that carries one model's equations to the other's. Shared words such
   as 'feedback', 'emergence' or 'resilience' establish nothing.
8. **Name the stock before the outcome.** For explanatory patterns such as P2,
   identify the mechanism in a case before looking at how the case turned out.

## 5. Working a thread

**Promote a case.** Open a lead. Read the passage that bears on the claim.
Correct the claim to match what the source says. Set `checked: true` and add a
`locator`. Log an audit entry, list the corrections and set `evidence_status`.

**Add a case.** Copy an existing record, give it a new `id` that matches the
file name, and start it at `recalled` unless you have the source open. Add
counter-cases as readily as supporting ones.

**Test a hypothesis.** Write the protocol in `studies/`. Log the
pre-registration. Then look at the data. Log the result whichever way it goes.

**Add a thread.** Add it to `threads/threads.json`, create its page with the
two generated-block markers, and give it at least one hypothesis and one case
that is not marked `supports`. The checker will hold you to that.

After any change:

```bash
python3 -I -B tools/oldways.py fmt
python3 -I -B tools/oldways.py build
python3 -I -B tools/oldways.py check
python3 -I -B tools/test_oldways.py
```

## 6. What the checker does and does not do

`tools/oldways.py check` enforces the shape of the records, the rules in the
tables above, that every reference resolves, that every thread has a
hypothesis and a counter-case, and that the generated Markdown is current.

It does not check that any claim is true, that a locator points where it says,
or that an audit entry describes a real check. Those rest on the people doing
the work and on review.

## 7. Relation to Aletheia

| Aletheia | Here |
|---|---|
| Law 1, keep re-entering the sources | Thread pages list leads and probes. Each surprise in one thread is a reason to reopen its neighbours. |
| Law 2, steelman before falsifying | A case that fails as worded is reworded to the strongest claim the source supports before it is retracted. |
| Law 3, independent verification | `verified` needs a second source and a second person. Tests need a control and a null. |
| Law 4, honest novelty | Everything starts `N0`. Failed and falsified checks stay in the audit log. |
| Law 5, no smuggling by vocabulary | Guard 7. Thread P3 is this law as a research question. |
| Own-terms-first | Guard 5. |
