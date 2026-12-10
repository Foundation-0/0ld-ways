# Studies

Empty for now. A study is the work that moves a hypothesis off `untested`.

Each study gets its own directory, named for the hypothesis it tests, for
example `studies/h-p2-01-stock-or-signal/`. It should hold:

- `README.md`: the question, the hypothesis id, the data, the method, the
  result and its limits, written so that someone else can repeat it.
- `PROTOCOL.md`: for a confirmatory test, the data, test, comparison and
  decision rule, committed and logged in
  [`verification/AUDIT_LOG.md`](../verification/AUDIT_LOG.md) before the data
  are inspected.
- The data, or a script that fetches it and pins it by SHA-256. Do not commit
  large upstream datasets.
- Code that runs with the Python standard library where it can. Exact
  arithmetic (`int`, `fractions.Fraction`) for anything that is checked.
- A check that someone other than the author has run, logged as an audit entry.

Exploratory work is welcome. It is labelled exploratory, it reports every
pattern looked at and not only the ones that came out, and it does not change
a hypothesis's status by itself.
