# A three-value IID example below three quarters

For each $n\ge6$, let the IID value be $1$ with probability $5/n$, $n^2$ with probability $13/(2n^3)$, and zero otherwise. There are exactly five ordinary prizes **in expectation**, and jackpots contribute exactly $13/2$ to the expected prophet welfare. Let $\mathrm{OPT}_n$ be the supremum of unnormalized expected online welfare over all feasible adaptive policies that know the law. Its ratio to the prophet falls below three quarters **in the limit**, hence for all sufficiently large $n$, not necessarily for every $n\ge6$:

$$
\frac{4294546863}{5750000000}\ \le\ \lim_{n\to\infty}\frac{\mathrm{OPT}_n}{nEX}\ \le\ \frac{46753933}{62500000}=0.748062928.
$$

The lower endpoint is about $0.746878$. These are two directions for **this example**. Only the upper direction transfers to the worst IID ratio $C_n$, giving $\limsup_n C_n\le0.748062928$ without assuming that $C_n$ converges. The [uniform lower guarantee](IID-FUTURE-MEAN.md) is a separate theorem.

## Where the limit comes from

Allow general fixed ordinary count mean $\lambda>0$, total jackpot expectation $q>0$, and jackpot size $H\to\infty$. Generate independent flags of probability $\pi=q/(nH)$, each overriding an independent ordinary marker of probability $\lambda/[n(1-\pi)]$. All pairs are independent. Let $R_{i-1}$ be the residual budget immediately before date $i$ in the experiment with the same ordinary markers but **all flags suppressed**. The optimal unnormalized welfare differs by $O_{\lambda,q}(H^{-1/2})$, uniformly in $n$ for admissible probabilities and $\pi\le1/2$, from

$$
\sup_\sigma E\left[\left(\sum_{i:\,\mathrm{marker}}\sqrt{a_i}\right)^2+\frac qn\sum_{i=1}^n R_{i-1}\right]. \tag{1}
$$

Indeed, couple a policy to the suppressed experiment with its same private random seed. Let $J,K$ be the independent counts of flags and markers. By the pathwise budget constraint, the ordinary square on any flagged path is at most $K$ and the cross term is at most $2\sqrt{HJK}$. The former costs at most $EK\,P(J\ge1)=O(H^{-1})$ in expectation; the latter costs $O(H^{-1/2})$ since $\sqrt J\le J$. The pure jackpot square on multiple-flag paths costs at most $H E[J(J-1)]\le q^2/H$. On a unique flag at $i$, the jackpot square is at most $HR_{i-1}$. This proves the upper direction of (1). Conversely follow a policy for (1) and spend the full residual at the first jackpot. Even retaining only its no-flag ordinary payoff and unique-flag jackpot squares loses at most $EK[1-(1-\pi)^n]+q[1-(1-\pi)^{n-1}]=O(H^{-1})$ from (1).

At **fixed $n>\lambda$**, sending $H$ to infinity gives (1) with datewise Bernoulli probability $\lambda/n$ (finite outcome space and uniformly bounded suppressed payoffs). It does not give a Poisson problem. In the **joint limit** $n,H\to\infty$ the answer is instead

$$
V_*=\sup_\sigma E\left[\left(\sum_{t\in N}\sqrt{a_t}\right)^2+q\int_0^1R(t)\,dt\right], \tag{2}
$$

where $N$ is a homogeneous Poisson process of rate $\lambda$. To see why the supremum passes to the limit, place each occupied Bernoulli date at a uniform point in its bin of length $1/n$. The jitters provide only private randomness; a discrete policy can simulate them, and the point-process policy knows the bin index. Allocations to zeros can be suppressed: they cannot increase rewards and decreasing the residual hurts the integral. Moving the charge in (1) to the actual hit times changes it by at most $q/n$ pathwise since spent shares sum to at most one. Couple the bin configurations to Poisson configurations of mean $\lambda/n$: conditional on a singleton, the location is uniform in either experiment. The probability of any mismatch is $O_{\lambda,q}(1/n+\pi)$ by summing the multiple-hit probabilities and discrepancies in nonempty probabilities. On the common space of point histories, any policy can be extended on histories outside its support. Its payoff is bounded by count $+q$; the two count second moments are uniformly bounded. Cauchy–Schwarz on the mismatch event therefore controls **all** policy expectations uniformly. This proves convergence to (2), including for $H=n^2$. In our example the ratio denominator is exactly $\lambda+q=23/2$.

## Upper certificate: bounding every policy

Use $B=32768$ equal blocks, $p=5/B$, and state $(s,r)$ = (accumulated root utility, square root of residual budget). The genie reveals the current block's count $K$ at its start, merges its $K$ ordinary prizes into one of value $K$, and charges rent $qr^2/B$ on the **start** residual. These are relaxations: spending fraction $u^2$ of the budget on $K$ hits adds at most $ru\sqrt K$ to the accumulated utility. Timing conditional on count conveys no information about later blocks. For each fixed continuation rule in relative-budget units, the value as a function of the initial state is $E(s+rZ)^2+r^2L$, with $L\ge0$. Taking the supremum over these rules preserves convexity, coordinatewise monotonicity and degree-two homogeneity. It suffices to bound $F(x)=V(x,1-x)$ by convex interpolation.

Given the values for the later blocks, a singleton block before rent has optimum $TF=\max V(s+ru,rw)$, over the unit quarter-circle $u^2+w^2=1$. In particular $TF\ge F$. The zero- and one-hit contributions sum to at most $F+p(TF-F)$. For $K\ge2$ even the prophet's continuation including this block's ordinary prizes is bounded in conditional expectation by $(s+r\sqrt{K+5+13/2})^2$: use Cauchy–Schwarz, at most five future hits in expectation, and future rent at most $(13/2)r^2$. Since $P(K\ge2)\le p^2/2$ and $E[K1_{K\ge2}]\le p^2$, Cauchy–Schwarz on this event bounds its contribution by $(p^2/2)(s+4r)^2$, using $2+5+13/2\le16$. Thus a valid step bound is

$$F+p(TF-F)+\frac{13}{2B}r^2+\frac{p^2}{2}(s+4r)^2.$$

The [checker](check_sparse_iid.py) uses grid $x=i/96$, $0\le i\le96$. It upper-bounds the singleton maximization by a circumscribed polygon. Put $A=64$. Tangents at consecutive rational circle parameters $j/A,(j+1)/A$ meet at

$$ (u,w)=\frac{(A(2j+1),\,A^2-j(j+1))}{A^2+j(j+1)},\qquad 0\le j<A.$$

Here the circle parametrization is $(2t,1-t^2)/(1+t^2)$. The whole quarter disk lies in the polygon cut out by the tangents and axes. Convexity bounds the maximum by a vertex; the origin and axis vertices are dominated by tangent intersections. At a vertex write $S=s+ru+rw$ and $x'=(s+ru)/S$. Homogeneity and convexity bound the next value by $S^2$ times the chord interpolation at $x'$. The checker rounds its two nonnegative interpolation weights **up** to multiples of $10^{-6}$, and all payoffs **up** to multiples of $10^{-9}$. Starting with the terminal value $s^2$, monotonicity of the step (in particular $1-p\ge0$) proves the enclosure by induction.

## Lower certificate: a feasible policy

Ignore all but the first hit in each block. At that hit independently accept it with probability $\rho/(1-e^{-p})$, where $\rho=p-p^2/2\le1-e^{-p}$. Thus a block supplies a playable hit with probability exactly $\rho$, independently across blocks. Charge rent on the **end** residual, undercounting the true integral. An index $i$ chooses a feasible continuation rule; its coefficients $m_i,h_i$ lower-bound the payoff by $s^2+2m_i sr+h_i r^2$ **for all states**, not only the indexed one. Start with both coefficients zero. On no playable hit, keep the same rule and obtain coefficients $(m_i,h_i+q/B)$. On a hit consider the feasible circle actions $(u,w)=(2t,1-t^2)/(1+t^2)$ for $t=j/A$, $0\le j\le A$. At design state $(i/96,1-i/96)$, select the continuation index $k$ nearest to $96x'$ for this action. The corresponding hit coefficients are bounded below by

$$ M=u+wm_k,\qquad J=u^2+2uwm_k+w^2(h_k+q/B). $$

Choose the action maximizing $2iM+(96-i)J$ using the rounded coefficients, then average its coefficients with the no-hit pair using weights $\rho,1-\rho$. This specifies a policy tree depending only on observations. Selecting $k$ is a choice of which actual rule to follow, **not** interpolation of an unknown value function. All checker weights and payoffs for this direction are rounded **down**. In particular the mixed update $a+\lfloor\rho(b-a)\rfloor$ in payoff units is safe even for a negative difference.

From this directory, reproduce with `python3 check_sparse_iid.py` (requires NumPy). In units of $10^{-9}$ unnormalized welfare the output endpoints are $8589093726$ and $8602723672$. Dividing by $23/2$ gives the claimed interval. Both recurrences use integer arithmetic only. Large upper-stencil numerators are formed with Python integers before conversion; each update checks that incoming coefficients lie in $[0,32\cdot10^9]$. With the fixed grids, the largest subsequent two-term upper numerator is less than $2.57\cdot10^{17}$ and lower numerators less than $6.72\cdot10^{16}$, well within signed 64-bit range. The checker supplies the component bounds at the operations in question. [Exact block-certificate receipt](IID-SPARSE-RECEIPT.json).

## This sparse family cannot approach one half

For any fixed $\lambda,q>0$ in (2), an explicit policy achieves at least $8/[25\log(5/3)]=0.62643686\ldots$ of $\lambda+q$. Set $c=2\log(5/3)$ and spend the fraction $f=\min(1,c/\lambda)$ of the residual at each ordinary hit. If $\lambda\le c$, the first-hit policy gets the same fraction $(1-e^{-\lambda})/\lambda\ge(1-e^{-c})/c$ of both components. Otherwise the expected residual integral is $(1-e^{-c})/c$. Write $h=\sqrt{1-f}$, $y=1+h$. Given $K$ hits the ordinary root sum is $\sqrt f(1-h^K)/(1-h)$; the Poisson generating function shows that the ordinary squared reward divided by $\lambda$ is $G(y)=y^2(1-2e^{-c/y}+e^{-c})/c$. Its minimum on $[1,2]$ is at an endpoint: $G'(1)>0$, and $cG''(y)=2(1+e^{-c})-2e^{-c/y}(2+2c/y+(c/y)^2)$ decreases in $y$, so $G'$ cannot cross from negative to positive. Both endpoint values equal $(1-e^{-c})/c$ because $e^{-c/2}=3/5$. This is a family-specific guarantee, not a sharp constant even for our example.
