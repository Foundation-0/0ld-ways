# V1 — The vantage

> The model that seeded this repository is itself a filter, weighted toward the written, digitised, recent and English.

## The claim

The cases and hypotheses here were first recalled by a language model, without looking
anything up. That model's sense of what humanity knows is weighted toward what was written,
digitised, recent and in English. The tacit and oral knowledge that the loss threads are about
is what it holds least of. It also sees resemblance between fields easily and cannot, unaided,
tell resemblance from identity.

There is a wider point. Each change of medium has been a filter, and access to knowledge
through models is a change of medium. What is not in the corpora may become the next thing
lost.

So the repository audits itself. The coverage tables in [INDEX.md](../../INDEX.md) show where
the seed is thick and thin, with the empty rows left in. [ORIGIN.md](../../ORIGIN.md) is
frozen, and every correction made while sourcing a case is logged with its kind, which turns
the verification work into a measurement of recall (H-V1-02).

## How it could be wrong

Models have read more old and non-English text than any one person. Digitisation and machine
learning have recovered material that was lost, as at Herculaneum. The skew in the seed may
partly reflect the real distribution of documented loss, since loss can only be registered
where some record survives. And human scholars carry the same biases with less breadth.

## What would count as evidence

A second seed from another vantage. The correction log. Comparison of the coverage tables over
time.

## First probes

1. Note the coverage tables at the seed commit as the baseline for H-V1-01.
2. Draw ten seed cases at random, source them and log the corrections for H-V1-02.
3. Seed a second set of cases from reference works that are not in English.
4. Ask people who hold craft or oral knowledge what the list of threads leaves out. A model cannot do this step.

## Leads not yet registered

Recalled, unchecked, and not yet written up as cases.

- The share of the world's languages with any substantial digital text.
- Models that restore damaged inscriptions.
- Language shares in large web crawls.
- Loss of the tails of a distribution when models are trained on model output.
- Programmes that digitise endangered archives and record endangered languages.

## Neighbouring threads

- [L1](../L1-hands/README.md) and [L4](../L4-dismissed-holders/README.md) hold what the model lacks.
- [L3](../L3-medium-filter/README.md) describes the mechanism the model is an instance of.
- [P3](../P3-shared-grammar/README.md) and [P5](../P5-convergence/README.md) are where its eye for resemblance is most likely to mislead.

<!-- BEGIN GENERATED: registered cases and hypotheses (tools/oldways.py build) -->

## Registered cases

| Case | Title | Role | Evidence | Confidence |
|---|---|---|---|---|
| [`collins-tea-laser`](../../cases/collins-tea-laser.json) | The TEA laser: a published design that only travelled with people | see L1 | recalled | high |
| [`digital-dark-age`](../../cases/digital-dark-age.json) | Digital decay: Domesday 1986 and the Apollo 11 tapes | see L3 | recalled | high |
| [`english-language-barrier`](../../cases/english-language-barrier.json) | Science not written in English | supports | recalled | medium |
| [`evans-narrowing`](../../cases/evans-narrowing.json) | Online access and the narrowing of citation | supports | recalled | medium |
| [`herculaneum-scrolls`](../../cases/herculaneum-scrolls.json) | Reading the Herculaneum scrolls | cuts_against | recalled | high |
| [`wikipedia-geography`](../../cases/wikipedia-geography.json) | The uneven geography of online knowledge | supports | recalled | medium |

## Hypotheses

| Hypothesis | Title | Status | Novelty |
|---|---|---|---|
| [H-V1-01](../../HYPOTHESES.md#h-v1-01) | A seed from another vantage would look different | untested | N0 |
| [H-V1-02](../../HYPOTHESES.md#h-v1-02) | Model recall fails on detail before it fails on substance | untested | N0 |

<!-- END GENERATED -->
