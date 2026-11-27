# A10 · Ex-post fair prophets at α = 1/2

An allocator observes values one at a time and must split a unit budget without knowing later draws. A prophet sees every value first. In the ex-post model of [Dütting, Feldman & Molina](https://arxiv.org/abs/2609.21826), the following ratios of expected welfare hold at α = 1/2. The 1/2 guarantee for non-identical independent laws is already in that paper. The matching three-draw upper bound and the Poisson reduction for the all-policy limit are written arguments, not machine formalizations.

A short unrefereed research note, with the archived receipts, reproduction instructions and limitations, is in [NOTE.md](NOTE.md).

| Independent draws | Sharp worst-case online / prophet | Proof |
|---|---:|---|
| Any laws, every fixed horizon n ≥ 2 | 1/2 | [Policy using only future means; variance induction](ALL-HORIZONS.md) |
| Identical law, two dates | 7/8 | [Optimal online split and matching three-value limit](TWO-DRAWS.md) |
| Identical law, three dates | ≈ 0.83285290386 (sharp, implicit constant) | [Universal policy and matching hard family](SHARP-THREE.md) · [integer interval certificate](SHARP-RECEIPT.json) |

These are **unrefereed written proofs**. The first policy adapts the projected proportional allocation idea of Manshadi, Niazadeh & Rodilitz. The paper's own theorem gives a single lower bound across the interval 0 < α < 1; the claims here concern one parameter only. [Sources and prior-art scope](SOURCES.md) · [Audit](AUDIT.md) · [Research ledger](STATE.md).

**Does the existing policy beat two thirds at every IID horizon? Yes.** At $\alpha=1/2$ it guarantees **at least 68.8%**. At each date, compare the current prize with the expected total still to come. The [two-thirds proof](TWO-THIRDS.md) strengthens the [earlier induction](IID-FUTURE-MEAN.md) by accounting for how much budget survives; it does not change the spending rule. On one explicit finite law, this rule gets **less than 72.7927%** ([exact comparisons](TWO-THIRDS-RECEIPT.json)). That ceiling is policy-specific. The [74.8062928% limiting ceiling](IID-SPARSE.md) holds even against optimal adaptive policies. The sharp constants are not determined. For a single fixed law the optimal ratio tends to one; the hard examples may change with the horizon.

**Can one free observation replace the common mean?** At two dates, yes for beating one half: [a sample comparison guarantees at least 72.36%](ONE-SAMPLE.md), up from exactly 50% with no advance information. But there is no uniform half guarantee with one sample. By six dates even the best distribution-free policy is capped at $29/60$; sublinear training samples have an asymptotic ceiling of $1/e$. This is a different information model from the known-mean 68.8% theorem. [Exact finite checks](ONE-SAMPLE-RECEIPT.json).

**Five dates is the last horizon at which one sample beats half.** A rule that compares the current prize to one quarter and four times the previous maximum guarantees **50.16760826…%** at five dates. Comparison-only rules are capped at 49.84%. The new constant is sharp for this particular numerical rule, not necessarily the best possible; the all-policy ceiling is 51.33…%. [Five-date proof](FIVE-GAPS.md) · [exact certificate](FIVE-GAPS-RECEIPT.json). This resolves the question left open in the archived one-sample note.

To replay the horizon-uniform and sparse-arrival certificates from this directory:

```sh
econ-lab verify --require-claim --receipt IID-HORIZONS-RECEIPT.json --inputs IID-FUTURE-MEAN.md IID-HORIZONS.md -- check_iid_horizons.py
econ-lab verify --require-claim --receipt TWO-THIRDS-RECEIPT.json --inputs TWO-THIRDS.md check_iid_horizons.py IID-FUTURE-MEAN.md -- check_two_thirds.py
econ-lab verify --require-claim --receipt IID-SPARSE-RECEIPT.json --inputs IID-SPARSE.md -- check_sparse_iid.py
econ-lab verify --require-claim --receipt ONE-SAMPLE-RECEIPT.json --inputs ONE-SAMPLE.md -- check_one_sample.py
econ-lab verify --require-claim --receipt FIVE-GAPS-RECEIPT.json --inputs FIVE-GAPS.md -- check_five_gaps.py
```

**Three IID dates:** The [earlier bounds](THREE-DRAWS.md) separated two and three dates. We then [solved the original three-value example](CONTINUATION.md) to within $3\times10^{-13}$ ([rational certificate](CONTINUATION-RECEIPT.json)). It is not the worst law. The [sharp three-date proof](SHARP-THREE.md) controls two continuation moments together; the second allocation depends on the first value. The worst ratio is approached, never attained. The universal inequality uses a computer-assisted proof; this is not a Lean formalization. Discovery of the inequality and its checker: GPT-6.2 Astra (`UniversalPolicy`); limiting upper: lead and `ExtremalLaw`.

From this directory reproduce the two continuation receipts:

```sh
econ-lab verify --require-claim --receipt CONTINUATION-RECEIPT.json --inputs CONTINUATION.md -- check_continuation.py
econ-lab verify --require-claim --receipt SHARP-RECEIPT.json --inputs SHARP-THREE.md THREE-SHARP-KERNEL.md -- check_three_sharp.py
```

From this directory, with `econ-lab` and SymPy in the same Python environment, reproduce the [algebra receipt](RECEIPT.json):

```sh
econ-lab verify --require-claim --inputs ALL-HORIZONS.md TWO-DRAWS.md -- check.py
```

The checker verifies symbolic identities, the sharp IID family's moments and limit, and a finite scenario tree. The probability and optimization arguments are in the written proofs. Research and proof drafting: OpenAI GPT-6.2 Astra (lead and all-horizon theorist); nonblind proof reviews: separate Astra workers; bibliographic retrieval and receipt support: GPT-6 Luna. This repository accompanies the unrefereed note [NOTE.md](NOTE.md).
