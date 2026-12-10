# 0ld-ways

Missed patterns in old knowledge.

This repository asks two questions. What did people once know that has since
been lost? And what patterns across thousands of years of learning have gone
unnoticed because nobody could hold enough of it at once to see them?

It starts from thirteen threads, each with a claim, a set of cases, and at
least one hypothesis that says what would count against it.

## Read this first

Everything here began as recall. A language model answered the two questions
from memory, without looking anything up, and that answer is kept unedited in
[ORIGIN.md](ORIGIN.md). The cases and hypotheses were broken out of it.

- **No claim in this repository has been checked against a source yet.** Every
  case is at `recalled`. The references are leads to follow, and some will turn
  out to be wrong.
- **No pattern here is claimed as new.** Every hypothesis is at novelty `N0`.
  Most have been noticed before inside one field or another.
- **The seed is skewed**, and the repository measures its own skew. See the
  coverage tables in [INDEX.md](INDEX.md) and thread
  [V1](threads/V1-vantage/README.md).

The work is to turn recall into checked cases and suggestive patterns into
tested ones, and to record what fails as carefully as what holds.

## The threads

Six ways knowledge gets lost:

| | Thread | Claim |
|---|---|---|
| [L1](threads/L1-hands/README.md) | Knowledge that lived in hands | Working knowledge that was never fully written down disappears within a generation once practice stops. |
| [L2](threads/L2-reason-lost/README.md) | Practice kept, reason lost | A practice held without a correct account of why it works is defenceless against a change that looks harmless. |
| [L3](threads/L3-medium-filter/README.md) | Filtered at changes of medium | Each change of medium keeps only what that generation chose to carry across, and neglect destroys more than catastrophe. |
| [L4](threads/L4-dismissed-holders/README.md) | Held by people who were conquered or dismissed | Knowledge is lost when its holders are destroyed, displaced or not believed. |
| [L5](threads/L5-too-obvious/README.md) | Too obvious to write down | What everyone knows goes unrecorded, and each generation takes the world it inherits as normal. |
| [L6](threads/L6-too-early/README.md) | Discovered before anyone could receive it | Correct results fail to spread when the receiving network is missing, so discovery is seldom the limiting step. |

Six patterns that may have been missed by not joining fields up:

| | Thread | Claim |
|---|---|---|
| [P1](threads/P1-proxy-trap/README.md) | The proxy trap | Compress a system into a measure and optimise the measure, and you degrade whatever the measure left out. |
| [P2](threads/P2-suppressed-failure/README.md) | Suppressing small failures buys large ones | Systems that are prevented from failing in small ways store up the conditions for failing in large ones. |
| [P3](threads/P3-shared-grammar/README.md) | A shared grammar of adaptive systems | A small set of formal structures and trade-offs recurs across fields under different names. |
| [P4](threads/P4-efficacy-vs-explanation/README.md) | Efficacy and explanation are separable | Whether a traditional practice works and whether its stated reason is true are separate questions. |
| [P5](threads/P5-convergence/README.md) | Convergence as evidence | Agreement between traditions that developed apart is evidence, and the question is evidence of what. |
| [P6](threads/P6-unjoined-literature/README.md) | Answers already published but never joined | Valid conclusions sit in the literature in pieces that no one has read together. |

And one audit of the whole enterprise:

| | Thread | Claim |
|---|---|---|
| [V1](threads/V1-vantage/README.md) | The vantage | The model that seeded this repository is itself a filter, weighted toward the written, digitised, recent and English. |

Each thread page gives the claim, how it could be wrong, what would count as
evidence, the first probes to run, and leads not yet written up.

## Layout

```text
0ld-ways/
├── README.md            this page
├── ORIGIN.md            the two questions and the unedited answer (frozen)
├── METHOD.md            evidence ladder, hypothesis ladder, guards, workflows
├── AGENTS.md            working rules for AI agents and people in a hurry
├── INDEX.md             every case by thread, with coverage tables (generated)
├── HYPOTHESES.md        the ledger of testable claims (generated)
├── threads/
│   ├── threads.json     the thread manifest
│   └── <id>-<name>/     one page per thread
├── cases/               one JSON record per case
├── hypotheses/          one JSON record per hypothesis
├── schemas/             JSON Schemas for the three record types
├── studies/             tests of hypotheses (empty so far)
├── verification/
│   └── AUDIT_LOG.md     every check that changed a status (empty so far)
└── tools/
    ├── oldways.py       checker and index builder, standard library only
    └── test_oldways.py  its tests
```

## Check it

Python 3.11 or later, no dependencies.

```bash
python3 -I -B tools/oldways.py check     # PASS ..., exit 0
python3 -I -B tools/test_oldways.py      # OK
python3 -I -B tools/oldways.py stats     # coverage tables
```

`check` validates every record against its schema and the rules in
[METHOD.md](METHOD.md), and confirms the generated pages are current. It says
nothing about whether a claim is true.

## Pull a thread

1. Pick a thread and read its page.
2. Take a case at `recalled` and open one of its leads.
3. Correct the claim to what the source says, record where you read it, and log
   the check in [`verification/AUDIT_LOG.md`](verification/AUDIT_LOG.md).
4. Add the cases the seed missed, especially ones that cut against the thread.
5. When a hypothesis has enough checked cases behind it, write a protocol in
   `studies/`, log it, and run the test.

The cheapest useful first step is the random draw in
[H-V1-02](HYPOTHESES.md#h-v1-02): source ten seed cases chosen by lot and count
what recall got wrong.

## Related repositories

- [Foundation-0/aletheia](https://github.com/Foundation-0/aletheia) is the
  method this repository follows.
- [Foundation-0/bayt-al-hikma](https://github.com/Foundation-0/bayt-al-hikma)
  holds work on the Arabic transmission of classical science, which bears on
  threads L3 and L6.
