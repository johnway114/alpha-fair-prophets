# One sample helps at two dates, but does not replace the mean

**Model.** The allocator knows the horizon $n$, not the common distribution $F$ or its mean $\mu$. It sees $k$ independent training draws from $F$ before making any decisions, then $n$ independent live draws from $F$, in fixed order. Only live draws receive shares. The pathwise budget is one. At $\alpha=1/2$ the ratio in [the ex-post model](SOURCES.md) is $E(\sum_i\sqrt{a_iX_i})^2/(n\mu)$. Let $G_{n,k}=\sup_A\inf_F$ of this ratio: the same online policy must serve every nonnegative law of finite positive mean. This reverses the information convention in our [known-mean result](TWO-THIRDS.md). One sample **total** is not a sample from each of $n$ marginals.

**Results (unrefereed).** $G_{2,0}=1/2$, whereas $(1+1/\sqrt5)/2\le G_{2,1}\le3/4$. With one sample, a guarantee above one half is also possible at three and four dates. For **every $n\ge6$** even one half is impossible: $G_{6,1}\le29/60$ and $\limsup_n G_{n,1}\le1/e$. These are bounds on worst-case performance, not sharp constants at positive sample size. The five-date half question is not settled by these certificates.

## Two live draws: a comparison suffices

Given the sample $S$ and first live prize $X$, spend $a=1/2+d\,\operatorname{sign}(X-S)$, with $d=1/\sqrt5$ and $\operatorname{sign}(0)=0$. Spend $1-a$ on the independent last prize $Y$. Exchangeability gives $Ea=1/2$ and $E[X\operatorname{sign}(X-S)]=E|X-S|/2$. Set $m=E\sqrt X$. Expanding the reward gives the exact ratio

$$\frac12+\frac{d}{4\mu}E|X-S|+\frac{m}{\mu}E[\sqrt X\sqrt{a(1-a)}].$$

Use $|X-S|\ge(\sqrt X-\sqrt S)^2$ and $\sqrt{a(1-a)}\ge\sqrt{1/4-d^2}=d/2$. The two gains add to at least $(d/2)(1-m^2/\mu)+(d/2)m^2/\mu=d/2$. Thus the guarantee is at least **72.36%**, including atoms and ties. If values vary little, splitting the budget earns the cross term. If values vary greatly, comparing against the sample directs more budget to large first prizes. Without a sample, equal shares guarantee at least $1/2$ pathwise at two dates; the converse follows below with $k=0$.

**This constant is sharp among comparison-only rules.** On continuous laws let $h,l$ be the expected first shares when the first live value is above or below the sample. Spend the remainder last without loss. The near-constant and rare-jackpot families described in the five-date section below apply equally at two dates. In the rare limit a unique first jackpot gets mean share $h$, and a unique last jackpot gets $1-(h+l)/2$, since the preceding two low observations are exchangeable. The limiting ratio is $1/2+(h-l)/4$. In the dense limit the ratio is $1/2+E g(a)$, $g(u)=\sqrt{u(1-u)}$. By concavity and symmetry, $E g(a)\le[g(h)+g(1-l)]/2\le g(1/2+d')$ for $d'=(h-l)/2$. If $d'<0$ the rare limit is below half; otherwise the two gains are bounded above by $d'/2$ and $\sqrt{1/4-d'^2}$. Their minimum is maximized at $d'=1/\sqrt5$. This matches the policy above. This restricted upper bound uses that $h,l$ do not change between the two families; numerical rules need not satisfy this.

## An upper bound against all fractional policies

We adapt the value-to-rank reduction of [Correa, Dütting, Fischer and Schewior, Theorem 2](https://arxiv.org/abs/1811.06114), whose objective is single stopping against an expected maximum. Here an allocator can spend on **many** dates and receives positive cross terms, while the prophet benchmark is the expected **sum** of the live prizes. The following steps explain the transfer; the classical stopping theorem alone does not give the claim.

First suppose $k\ge1$ and write $N=n+k$. Treat the first $k$ positions as unavailable for spending. Fix any policy (including randomized policies), $R>1$ and $\delta>0$. On a numerical prefix $h$ of length $j$, let $u_j(h)$ be the expected share at that date averaging only over the private seed. On every fixed full sequence, nonanticipation and the budget imply that these expected shares sum to at most one. This does not replace the policy by its mean for the nonlinear welfare.

On the ladder $\{R^i:i\ge1\}$, give each $j$-element subset the vector of colors $\lfloor u_j(h)/\delta\rfloor$ for all its $j!$ orderings. Each coloring has finite range. Repeated application of infinite Ramsey's theorem, once per live prefix length, gives an infinite subladder homogeneous for every coloring. For completeness, the infinite-subset theorem follows by induction from infinite pigeonhole: for a coloring of $(d+1)$-sets choose a first point and thin its infinite tail until all $d$-sets joined to that point have the same color. Repeat on nested tails, then keep infinitely many chosen points whose associated color is the same. The first point in any chosen $(d+1)$-set determines its color.

On distinct prefixes of this subladder the shares rounded down to multiples of $\delta$ depend only on relative ranks. They form a feasible fractional rank rule: every rank trajectory has a numerical realization there. One independent uniform threshold converts it to a stopping rule, stopping when the cumulative rounded share crosses that threshold. Conditional on a fixed permutation its probability of stopping at each date is precisely the rounded share. In particular the expected *unrounded* share at the overall maximum, averaged over a uniform permutation of any fixed distinct set, is at most $p_{N,k}+\delta$, where $p_{N,k}$ is the best probability of selecting the maximum by ranks alone with the first $k$ positions unavailable.

Choose $F$ uniform on any $L\ge N$ points of the homogeneous subladder. When all draws are distinct let $M$ be the maximum **including the training draws** and $J$ its position. The sum of every other draw is at most $M/(R-1)$. Pathwise Cauchy–Schwarz and the budget give

$$\frac{(\sum_i\sqrt{a_i X_i})^2}{M}\le\left(\sqrt{a_J}+\sqrt{(1-a_J)/(R-1)}\right)^2\le a_J+1/\sqrt{R-1}+1/(R-1),$$

with $a_J=0$ if $J$ is a training date. Conditional on the distinct unordered set, the order is uniform and $M$ is fixed. On collisions the reward is at most the sum of live values. **Given any one live value**, the conditional probability of a collision anywhere is at most $\binom N2/L$ (each pair ties with probability $1/L$). This bounds the value-weighted error, not just the probability of a bad path. Since $EM\le N\mu$, the ratio is bounded by

$$\frac Nn\left(p_{N,k}+\delta+1/\sqrt{R-1}+1/(R-1)\right)+\binom N2/L.$$

The adversarial support can depend on the policy. Taking the three errors arbitrarily small proves $G_{n,k}\le (N/n)p_{N,k}$. In particular no single law need defeat every policy: on a specified law the allocator could hard-code its mean.

### The secretary calculation and the horizon boundary

The relative rank of position $j$ in a uniform permutation is uniform on $1,\ldots,j$, independently of the previous relative ranks (the insertion ranks encode the permutation bijectively). A record at $j$ is the global maximum with conditional probability $j/N$. With $V_N=0$, the optimal success probability after $j-1$ positions satisfies $V_{j-1}=V_j+j^{-1}(j/N-V_j)_+$ on available dates. As $j$ increases, the record payoff increases and the continuation value decreases. Thus an optimal rule skips $r\ge k$ positions and takes the next record. If the maximum is at $j>r$, the preceding maximum lands among the first $r$ positions with probability $r/(j-1)$. Hence

$$G_{n,k}\le\max_{k\le r<N}\frac r n\sum_{j=r}^{N-1}\frac1j\quad(k\ge1).$$

The same argument without training uses the ordinary secretary value (also allow selecting at position one). At $n=2$ this is exactly $1/2$; the equal-share lower bound then proves the asserted no-sample contrast.

With $k=1$, the ceilings for $n=2,3,4,5,6,7$ are respectively $3/4,11/18,13/24,77/150,29/60,459/980$. For $n\ge8$ the ceiling is at most $1/n+1/e<1/2$: bound the sum by $1/r+\log(n/r)$ and maximize $(r/n)\log(n/r)$. More generally $G_{n,k}\le1/n+(n+k)/(ne)$ for $k\ge1$. Consequently even $k=o(n)$ samples yield $\limsup G_{n,k}\le1/e$ (zero samples can be bounded by one). An asymptotic guarantee $c>1/e$ requires $\liminf k/n\ge ec-1$; this is **necessary, not sufficient**. In particular an asymptotic half guarantee needs at least $(e/2-1-o(1))n$ samples.

## A finite check at three and four dates

Attach independent continuous tie keys as the observations arrive, and order the (value, key) pairs lexicographically. Conditional on these sorted pairs **without time indices**, their arrival order is uniform, including for atomic laws. A record means larger than **every** previous pair including the sample. The following rules spend the square of the specified amplitude times the remaining budget. Spend all on the last date.

| Live dates | Pre-final record amplitudes in time order | Pre-final nonrecord amplitudes |
|---|---|---|
| 3 | $12/13,\ 99/101$ | $40/401,\ 20/101$ |
| 4 | $3/5,\ 99/101,\ 99/101$ | $40/401$ on each date |
| 5 | $900/2581,\ 247/265,\ 195/197,\ 675/677$ | $48/577,\ 19/181,\ 108/733,\ 16/65$ |

Why a finite permutation check covers **all laws**: write the sorted square-root values as a nonnegative sum $\sum_{j=1}^{N}d_j\mathbf1_{\mathrm{top}\ j}$ of nested indicators. For a permutation let $H_j$ be the sum of the root shares allotted to the live members of the top $j$. These variables increase in $j$, so $H_iH_j\ge H_{\min(i,j)}^2$. The conditional expected sum of live values is $\sum_{i,j}d_i d_j n\min(i,j)/N$. It therefore suffices to lower-bound $E H_j^2/(nj/N)$ for every $j$. Enumerating all 24 or 120 permutations with exact rational root shares proves guarantees **above 58.5% and 51.8%**, respectively. These are feasible guarantees, not optimality assertions. [Checker](check_one_sample.py) · [receipt](ONE-SAMPLE-RECEIPT.json).

## What fails at five dates if a policy only uses ranks?

At five live dates the all-policy ceiling $77/150$ exceeds one half. But `SampleGuarantee` found a smaller upper bound for rules that use only the relative ordering of the sample and observations: **$623/1250=49.84\%$**. This excludes even randomized, full-rank-history rules, not policies that react to the sizes of gaps. Here is the certificate.

Consider six IID continuous draws (one training, five live), so their unconditioned ranks are a uniform permutation. Write $I_t$ for a record on live date $t$, and $a_t$ for its allocation. On a law uniform on $[1,1+\epsilon]$, the policy ratio tends to $D=E(\sum_t\sqrt{a_t})^2/5$. Separately, use a law with probability $p$ uniform on $[p^{-2},p^{-2}+1]$ and otherwise uniform on $[1,2]$. As $p\downarrow0$ the ratio tends to $B=E\sum_t(t+1)I_t a_t/5$. Indeed, the denominator is asymptotic to $5/p$; no jackpots contribute $O(1)$ to the numerator, multiple jackpots contribute $O(1)$ in expectation by the summed-value bound, and cross terms on single-jackpot paths are $O(1)$ in expectation. A single jackpot in the sample contributes no leading live welfare. With a unique jackpot at live $t$, the prefix order is exactly that of an ordinary permutation conditional on $I_t=1$, an event of probability $1/(t+1)$. Across both families the same rule is evaluated on ranks; this is where the argument would fail for numerical policies.

The worse limit is bounded above by $wB+(1-w)D$, $w=23/25$. On each permutation let $J$ be the first record among live positions $2,3,4$, or position 5 if none. Set $\gamma_J=8$; elsewhere set $\gamma_t=2$ on a first-date record, 3 on other records, and 1 on nonrecords. Write $G=\sum_t\gamma_t$. Pathwise $(\sum_t\sqrt{a_t})^2\le\sum_t a_t G/\gamma_t$. Thus the mixture is bounded above by an online *linear* allocation payoff with prices

$$z_t=\big[w(t+1)I_t+(1-w)E(G/\gamma_t\mid I_1,\ldots,I_t)\big]/5.$$

Conditioning on the full observed rank history (and private seed) gives the same conditional weight: future insertion ranks are independent of past insertion ranks, and the weights use only record flags. Linear shares can be rounded to a stop with one independent uniform threshold, as above. At each flag prefix the best value is the larger of its stop price and conditional continuation; extra nonrecord ranks cannot improve that comparison. [Exact enumeration](check_one_sample.py) sums prices over all $6!$ permutations and applies this recursion to the flag prefixes, giving $623/1250$. This is a finite upper certificate for *rank-only* rules; it narrows the remaining question to policies that use the numerical prizes.

On the attainable side, the five-date row above certifies more than **48.56%** by the same nested-indicator calculation on all 720 permutations. Thus the rank-only minimax value lies between 48.56% and 49.84%, whereas the unrestricted value lies between 48.56% and $77/150$ (about 51.33%).

## Even without a sample, one quarter survives at every horizon

The upper bound below one half does **not** imply a collapse to zero. In fact a policy using no training observations earns at least one quarter, even for an arbitrary fixed list of nonnegative prizes presented in uniform random order. Set $N=n$, $T_t=\sum_{i\le t}X_i$ and

$$s_t=\frac{2Nt}{N^2+t^2},\qquad c_t=\frac{N^2-t^2}{N^2+t^2},\qquad s_t^2+c_t^2=1.$$

On live date $t$, spend the fraction $s_t^2 X_t/T_t$ of the remaining budget (zero if $T_t=0$). A prize receives more if it is large relative to everything seen so far; the multiplier increases with time. This rule uses numerical values, not their ranks alone.

Fix the full unordered list, and let $R_t$ be the residual budget after $t$ dates, $R_0=1$. Conditional on the unordered first $t$ prizes, their order is uniform. Exposing the last of them leaves a uniform order for its predecessors. By induction,

$$E[\sqrt{R_t}\mid\text{unordered first }t]\ \ge\ B_t:=\prod_{i=1}^t q_i,\qquad q_i=1-(1-c_i)/i.$$

Indeed $\sqrt{1-s_t^2u}\ge1-(1-c_t)u$ on $[0,1]$ by concavity. The mean of $u=X_t/T_t$ over the possible last elements of the prefix is $1/t$ when $T_t>0$, and zero otherwise. Apply the induction hypothesis to the previous prefix for each possible last element, then average. This conditioning also gives $E\sqrt{a_t X_t}\ge B_{t-1}s_t E[X_t/\sqrt{T_t}]$ (zero at a zero prefix). Since $T_t\le T_N$ and $E X_t=T_N/N$, the latter is at least $B_{t-1}s_t\sqrt{T_N}/N$; the all-zero case is immediate.

Put $D_{N+1}=0$ and $D_t=s_t+q_tD_{t+1}$, so $D_1=\sum_{t=1}^N B_{t-1}s_t$. Backward induction gives $D_t\ge (N^2-(t-1)^2)/(2N)$: substituting the claimed lower bound for $D_{t+1}$ gives exactly

$$s_t+q_t\frac{N^2-t^2}{2N}=\frac{N^2-(t-1)^2}{2N}+\frac{1}{2N}.$$

Thus $D_1\ge N/2$. Sum the root-utility bounds, then use Jensen to square: $E[(\sum_t\sqrt{a_tX_t})^2]\ge T_N/4$. Averaging over the multiset proves the IID result with atoms or unbounded finite-mean laws. In particular, with one sample, the asymptotic worst-case guarantee lies between $1/4$ and $1/e$ in the sense of lower and upper limits. Neither sharpness nor existence of a limit is established. For comparison, applying the source paper's Theorem 4.6 to the last half of an IID sequence using the first half and the free sample as training gives $1/24$ at this parameter.

**Scope and credit.** The two-date comparison rule was derived by the lead; `SampleLimit` and the lead developed the adaptation of the stopping obstruction; `SampleGuarantee` supplied the three-to-five-date certificates and the uniform quarter guarantee. All are GPT-6.2 Astra. See [prior-work limits](SOURCES.md) and [nonblind internal reviews](AUDIT.md). Nothing here is peer reviewed or a priority claim.
