# Five decisions: numerical prize sizes suffice to beat one half

**Result (unrefereed).** At ex-post fairness parameter $\alpha=1/2$, give the allocator one free training observation, then five live observations, all IID from an unknown nonnegative law with finite positive mean $\mu$. The allocator knows neither the law nor its mean. A deterministic rule guarantees **50.16760826…%** of the prophet's expected welfare. This is the exact worst-case ratio **for the rule below**, not the optimal ratio among all rules. With [the earlier results](ONE-SAMPLE.md), one sample total suffices to beat one half at every horizon through five, and no rule can guarantee half at any horizon from six onward. At five dates the unrestricted optimum is between the constant below and $77/150$ (51.33…%); the upper bound for comparison-only policies is $623/1250$ (49.84%). The older note and its receipt are retained unchanged.

## Policy

Let $M$ be the largest prize already seen, **including the training draw but not the current draw**. Classify the current prize $X$ as low if $4X<M$, high if $X>4M$, and middle otherwise. Both equalities and zero against zero are middle. For dates 1–4 spend the fraction $s(u)^2$ of the budget still available, where $s(u)=2u/(1+u^2)$. The root of the retained fraction is $c(u)=(1-u^2)/(1+u^2)$. Low always uses $u=0$. Spend all remaining budget at date 5.

| Date | Middle parameter $u$ | High parameter $u$ |
|---:|---:|---:|
| 1 | $1/32$ | $3/16$ |
| 2 | $3/29$ | $16/21$ |
| 3 | $2/5$ | $29/32$ |
| 4 | $25/28$ | $25/26$ |

The rule deliberately distinguishes an ordinary new record from a prize more than four times the previous maximum. It preserves budget early on comparable prizes and spends more on them closer to the end. No random tie keys, scale estimate, or distributional input are required.

## The two test families and the exact constant

Write $m_t,h_t$ for the middle and high parameters in row $t$, and $r_t=\prod_{j<t}c(m_j)^2$ for the residual budget after a prefix of middle prizes. For a continuous law uniform on $[1,1+\epsilon]$, all decisions use middle or final when $\epsilon<1$. As $\epsilon\downarrow0$, the ratio tends to $(\sum_{t=1}^4\sqrt{r_t}s(m_t)+\sqrt{r_5})^2/5=0.59389061\ldots$.

The contrasting fixed multiset of six prizes $(0,0,0,0,0,1)$ gives, under a uniform random permutation, the exact ratio

$$C=\frac{\sum_{t=1}^4 r_t s(h_t)^2+r_5}{5}
=\frac{22093712170084259050742193859042203749376}{44039795666751631334531101018596142578125}>\frac{627}{1250}=0.5016.$$

A unique positive live draw sees only zero-against-zero comparisons beforehand. If the sample gets the positive prize, both the live welfare and prophet benchmark are zero. The unconditional expected benchmark is $5/6$, not one. For IID Bernoulli$(p)$ prizes, the all-zero event contributes nothing; the chance of two or more positive prizes is $O(p^2)$, with welfare bounded above by five. The single-positive contribution dominates the denominator $5p$ as $p\downarrow0$. Hence $C$ is also an IID **upper** bound for this particular rule. The continuous rare-jackpot family in the earlier note gives the same limit: the low draws in $[1,2]$ are mutually middle, the unique live jackpot is high, and multiple jackpots and single-jackpot cross terms are lower order after normalization. Neither limiting test proves a lower bound for other laws; that is the purpose of the next argument.

## Why finitely many integer comparisons cover all numerical values

Fix an arbitrary multiset of six prize square roots $0\le x_0\le\cdots\le x_5$. Randomly permute its six **indices**, using the first as the sample; this also works with duplicates. The online unnormalized welfare is $(\sum_{t=1}^5\sqrt{a_t X_t})^2$. The prophet, who knows the live prizes, obtains their sum by allocating proportionally to them (Cauchy–Schwarz). Its conditional expectation is $(5/6)x^\top x$, since each index is live with probability $5/6$. The common welfare normalization cancels. If the top value is zero there is nothing to prove; otherwise scale the top root to one.

**1. Fix the comparisons, not the values.** For each sorted index $j$ define $b_j=\min\{i:x_j\le 2x_i\}$. The sequence $b$ is nondecreasing with $0\le b_j\le j$. When comparing a current index $j$ to the previous maximum index $i$, high means $i<b_j$, low means $j<b_i$, and all other cases are middle. Thus for any fixed $b$ and permutation $\pi$, the vector $d_\pi$ of root budget shares **in sorted-index order** is fixed, with a zero for the sample. Its payoff on $x$ is $(d_\pi^\top x)^2$. The actual data always select a well-defined table, even when values coincide.

**2. Enclose that region by a polytope.** Keep the sorted order and $x_5=1$. For $i<j$ impose $x_j\ge2x_i$ if $i<b_j$, and $x_j\le2x_i$ otherwise. Replacing strict inequalities by weak ones gives a closed bounded polytope containing the actual region. We freeze its table $b$ throughout, including at its vertices: a boundary vector could have a different actual table, so reevaluating its decisions there would be incorrect.

At any vertex, draw edges between positive coordinates whenever a tight comparison or ordering constraint makes them equal or one twice the other. If a component were not joined to coordinate 5, scaling that component by $1+\epsilon$ or $1-\epsilon$ would preserve its tight relations and leave all slack inequalities feasible for small enough $\epsilon$. No positive coordinate has a tight homogeneous comparison with a zero coordinate. This contradicts extremality. Therefore every positive coordinate is a power $2^{-e}$ linked to coordinate 5, with exponent changes along edges at most one. No integer exponent between zero and the largest can be skipped; there are only six coordinates. Every vertex is thus a string of zeros followed by positive entries with each successive ratio one or two. There are just 63 candidates across all tables: working down from the top, copy it, halve it, or fill the rest with zeros. Multiplying normalized candidates by 32 makes them all integral. The checker filters these candidates against the closed inequalities of each table; it need not determine which feasible ones are true vertices.

**3. Check all mixed pairs.** Let $A_b=\sum_{\pi}d_\pi d_\pi^\top$ over the $6!=720$ permutations. For all feasible candidate pairs $v,w$ in this same table, check

$$v^\top A_b w\ \ge\ 600 C\,v^\top w,\qquad 600=720\cdot(5/6).$$

Checking only $v=w$ would not suffice: welfare has cross terms. Every point of the polytope is a convex combination of its vertices. Expanding its quadratic form in that combination proves the inequality at the point, since every mixed coefficient is nonnegative after subtracting the benchmark. Undoing the scaling proves the expected-welfare bound for **every fixed multiset in random order**. Conditioning the six IID observations on their sorted values and then averaging gives $E[W]\ge C\cdot5\mu$ for every allowed law, including atoms, unbounded support and zeros. This is an expected ratio against the expected benchmark, not a pathwise guarantee.

**Exact certificate.** [check_five_gaps.py](check_five_gaps.py) enumerates 132 monotone tables, 720 permutations per table and 6,549 within-table candidate pairs. It clears the common denominators in the root shares and compares integer products, then checks that the least mixed ratio equals the rare-jackpot value $C$. Floating-point optimization suggested the small rational parameters, but does not enter the guarantee. [Receipt](FIVE-GAPS-RECEIPT.json) · [nonblind internal reviews](AUDIT.md) · [bounded prior-work search](SOURCES.md).

**Decision and credit.** Stop the five-date half-guarantee question: the constructive alternative holds. Optimizing the remaining gap to $77/150$ is a separate question. The lead (GPT-6.2 Astra) designed the numerical policy and chamber certificate. `GapConstruction` independently computed the full certificate after being given the policy and proposed reduction; `GapLimit` challenged the continuum proof. Neither review was blind or external. We do not claim priority.
