# IID ex-post fair-prophet ratios at α = 1/2

**Status.** Computer-checked, unrefereed, not independently reviewed by a human.

In Dütting, Feldman and Molina's ex-post model at α = 1/2, two IID draws have a sharp online/prophet ratio of 7/8 and three draws about 0.83285; one policy that needs only the common mean guarantees at least 68.8% at every horizon, while a finite example holds that same policy below 72.7927%, and a different family holds even an optimal policy below 75% in the limit. Unrefereed, with exact checkers. The 1/2 guarantee for non-identical independent laws is already in the source paper.

## Problem

An allocator observes nonnegative values one at a time and must split a unit budget without knowing later draws. A prophet sees every value first. This note works in the ex-post α-fair model of Dütting, Feldman and Molina ([arXiv:2609.21826](https://arxiv.org/abs/2609.21826)), at the single parameter α = 1/2. At that parameter, after a common normalisation, the prophet's welfare is the sum of the values. Ratios below compare expectations, not expected ratios. The source paper's Theorem 4.2 gives a uniform lower bound of e^{-π²/6} for every α in (0, 1). A sharpened specialised KL argument in that paper already yields a competitive ratio of 1/2 at α = 1/2.

## Results

- **Any independent laws, every fixed horizon n ≥ 2.** The sharp worst-case online/prophet ratio is 1/2. A policy that spends in proportion to the current value versus the expected sum still to come attains the lower bound; a deterministic-first, rare-second longshot rules out more. This lower bound is already in [arXiv:2609.21826](https://arxiv.org/abs/2609.21826). The longshot is a classical construction, also used in that paper's appendix. The argument recorded here is a variance induction, in [ALL-HORIZONS.md](ALL-HORIZONS.md), not a priority claim.
- **Identical law, two dates.** The sharp ratio is 7/8. No individual nonzero IID law attains it. Restricting attention to zero-or-prize laws would instead give 9/10. See [TWO-DRAWS.md](TWO-DRAWS.md).
- **Identical law, three dates.** The sharp ratio is approximately 0.83285290386. A policy that uses only the common mean guarantees it for every IID law; no policy can do better uniformly on a limiting sequence of three-value laws. The infimum is approached, never attained. A first explicit three-value law is not the worst: its optimum lies in (0.8354167060949, 0.8354167060952). See [SHARP-THREE.md](SHARP-THREE.md). The matching three-draw upper bound, which controls optimal policies on the escaping family, is a written argument, not a machine formalisation. The lower bound uses a computer-assisted continuum inequality, certified in [SHARP-RECEIPT.json](SHARP-RECEIPT.json).
- **Identical law, every finite horizon, one explicit policy.** The same future-mean rule — compare today's prize with the expected total still to come — guarantees at least 86/125 = 68.8% of expected prophet welfare. It needs only the common mean. This strengthens an earlier 64.255% induction for the same rule, in [TWO-THIRDS.md](TWO-THIRDS.md). On one explicit 3,500-draw three-value law, this policy gets less than 72.7927%. That ceiling is policy-specific and does not rule out a better policy.
- **A limit against all adaptive policies.** An explicit IID triangular array of rare jackpots holds even an optimal policy to a limiting ratio in [4294546863/5750000000, 46753933/62500000], i.e. about 74.6877%–74.8063%. Thus the optimum stays below 75% in the limit. The reduction of that example to a Poisson control problem is a written argument, not a machine formalisation; the block certificates for the limiting control problem are in [IID-SPARSE-RECEIPT.json](IID-SPARSE-RECEIPT.json). For any one fixed law with finite positive mean, the optimal ratio still tends to 100%. Neither all-horizon constant (the 68.8% policy guarantee, nor the all-policy limit) is claimed to be sharp. Four dates and other values of α are separate questions.

## Archived receipts

All of the following checkers reported `passed: true` on 27 November 2026, on Python 3.13.5, platform `macOS-26.5.2-arm64-arm-64bit-Mach-O`.

- [RECEIPT.json](RECEIPT.json) (`check.py`, 15:49:13 UTC, 0.5824 seconds, `PROVED_UNIVERSAL`). Domain: displayed polynomial identities and sharp-family moment and limit formulas only. Also records a four-date tree policy ratio `1431/1700`.
- [THREE-RECEIPT.json](THREE-RECEIPT.json) (`check_three.py`, 15:54:10 UTC, `COUNTEREXAMPLE_FOUND`). Upper ratio `617132/735075` on a specified three-atom law; not the optimal three-date constant.
- [CONTINUATION-RECEIPT.json](CONTINUATION-RECEIPT.json) (`check_continuation.py`, 16:13:51 UTC, `PROVED_FINITE_DOMAIN`). Optimum on that finite law between `8354167060949/10000000000000` and `1044270882619/1250000000000`.
- [SHARP-RECEIPT.json](SHARP-RECEIPT.json) (`check_three_sharp.py`, 16:13:56 UTC, 4.2449 seconds, `PROVED_UNIVERSAL`, 27,800 nodes visited, 0 remaining). Certified guarantee interval numerators `3020572138257663563364329` to `3020572138257663668341083`, denominator `3626777458843887524118528` (about 0.83285290386153). This certifies the continuum inequality used in the lower direction, not the separate analytic upper argument.
- [IID-HORIZONS-RECEIPT.json](IID-HORIZONS-RECEIPT.json) (`check_iid_horizons.py`, 16:30:07 UTC, `PROVED_UNIVERSAL`). Future-mean ratio strictly above `12851/20000`; 484 Bernstein coefficients.
- [IID-SPARSE-RECEIPT.json](IID-SPARSE-RECEIPT.json) (`check_sparse_iid.py`, 16:32:00 UTC, `PROVED_FINITE_DOMAIN`, 32,768 blocks). `lower_ratio` `4294546863/5750000000`, `upper_ratio` `46753933/62500000`. The Poisson reduction itself is a written proof.
- [TWO-THIRDS-RECEIPT.json](TWO-THIRDS-RECEIPT.json) (`check_two_thirds.py`, 16:52:12 UTC, 0.0823 seconds, `PROVED_UNIVERSAL`). `uniform_lower_ratio` `86/125`; `two_thirds_discriminant` `-1753/101250`; `stronger_discriminant` `-444517/175781250`; policy-specific witness upper ratio `363963073918806743/500000000000000000` at n = 3500 on the specified three-value law.

## How to reproduce

From this directory, with `econ-lab` and SymPy in the same Python environment:

```sh
econ-lab verify --require-claim --inputs ALL-HORIZONS.md TWO-DRAWS.md -- check.py
econ-lab verify --require-claim --receipt CONTINUATION-RECEIPT.json --inputs CONTINUATION.md -- check_continuation.py
econ-lab verify --require-claim --receipt SHARP-RECEIPT.json --inputs SHARP-THREE.md THREE-SHARP-KERNEL.md -- check_three_sharp.py
econ-lab verify --require-claim --receipt IID-HORIZONS-RECEIPT.json --inputs IID-FUTURE-MEAN.md IID-HORIZONS.md -- check_iid_horizons.py
econ-lab verify --require-claim --receipt TWO-THIRDS-RECEIPT.json --inputs TWO-THIRDS.md check_iid_horizons.py IID-FUTURE-MEAN.md -- check_two_thirds.py
econ-lab verify --require-claim --receipt IID-SPARSE-RECEIPT.json --inputs IID-SPARSE.md -- check_sparse_iid.py
```

The probability, optimisation and reduction arguments that are not covered by a receipt are in the written proofs.

## Limitations and risks

- The 1/2 guarantee for non-identical independent laws should not be described as a new theorem. It is already in the source paper.
- The matching three-draw upper bound and the Poisson reduction for the sparse all-policy limit are written arguments. They are not certified merely by the accompanying receipts.
- The 68.8% all-horizon figure is a guarantee for one explicit policy, not a proof that every policy is so limited. The 72.7927% finite ceiling is likewise policy-specific.
- Neither all-horizon constant is sharp. Four dates, other fairness parameters, and the value of knowing the mean versus a single advance sample are left open here.
- Reviews recorded in [AUDIT.md](AUDIT.md) are internal, non-blind AI reviews, not human or journal refereeing, and not a Lean formalisation. The literature check in [SOURCES.md](SOURCES.md) is bounded and is not a priority certificate.

## Credit

The model, the general ex-post lower bound, and the 1/2 guarantee at α = 1/2 belong to Dütting, Feldman and Molina. The projected proportional allocation idea used for the future-mean policy follows Manshadi, Niazadeh and Rodilitz; their theorem is not the prophet inequality recorded here. Local research and proof drafting used OpenAI GPT-6.2 Astra as lead and all-horizon theorist, with named Astra workers for the three-date inequality (`UniversalPolicy`) and limiting upper family (`ExtremalLaw`). Non-blind proof reviews were by separate Astra workers. Bibliographic retrieval and receipt support used GPT-6 Luna. Computational independence here means separate implementations and contexts, not outside human review.

## References

- Paul Dütting, Michal Feldman and Mathieu Molina, *Fair Prophets*, [arXiv:2609.21826](https://arxiv.org/abs/2609.21826).
- Vahideh Manshadi, Rad Niazadeh and Scott Rodilitz, *Fair Dynamic Rationing*, [doi:10.1287/mnsc.2023.4700](https://doi.org/10.1287/mnsc.2023.4700).
