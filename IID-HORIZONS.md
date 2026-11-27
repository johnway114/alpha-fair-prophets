# Identical distributions give a uniform advantage at α = 1/2

Let $C_n$ be the infimum, over IID nonnegative integrable $X_1,\ldots,X_n$ of positive mean $\mu$, of the best online expected welfare divided by the prophet's expected welfare. The allocator observes the current value before spending; the budget is one on every path. As in [the source model](SOURCES.md), the common normalization cancels: the numerator is $E(\sum_i\sqrt{a_i X_i})^2$ and the denominator is $n\mu$. The distribution can change with $n$.

**Lower bound.** $C_n\ge 5/8$ for every $n\ge1$. This is not a claim of sharpness. The policy uses only $n$ and $\mu$: set $k=(7/16)n\mu$ and, on seeing $x$, spend the fraction $x/(x+k)$ of the remaining budget. Spend all that remains on the last observation. Thus a large prize gets a larger share without exhausting the budget on ordinary early prizes.

### Expected welfare of the policy

Write $c=7/16$, $f=X/(X+k)$, $p=Ef>0$, $q=1-p$, $r=E\sqrt{1-f}$, and $t=(1-r)/p$. Here $0<f<1$ on positive values and $1/2\le t<1$: under the probability measure with density $f/p$, $t$ is the mean of $s=1/(1+\sqrt{1-f})$. Let $A=\sqrt{fX}$. The identities

$$E A^2=\mu-kp,\qquad E[A\sqrt{1-f}]=\sqrt k\,p,\qquad EA\ge\sqrt k\,p\,t/(1-t)$$

follow from $X=kf/(1-f)$ and Jensen's inequality for $s/(1-s)=1/\sqrt{1-f}$ under that measure. Finite first moment of $X$ suffices: $A^2\le X$.

For now use the same fraction even at the last date. The sum of the diagonal contributions to expected welfare is $(\mu-kp)(1-q^n)/p$. In a pair of different dates, the squared budget multiplier before the first has mean $q^i$, and the square-root multiplier between the two has mean $r^j$, where $i,j$ count preceding and intervening dates. The earlier date contributes $E[A\sqrt{1-f}]$, the later one $EA$. All these factors are independent. For each fixed $i$, the product $t\sum_{j=0}^{m-1}(1-pt)^j=[1-(1-pt)^m]/p$ increases with $t$, as does $1/(1-t)$. Thus, in the lower bound for the sum of cross terms, one can use $t=1/2$ **after summing over the intervening gap**. The result is

$$2kp^2\sum_{i+j\le n-2}q^i(1-p/2)^j=4k[1-2(1-p/2)^n+q^n],$$

where the indices are nonnegative and the equality sums two geometric series. Spending the whole remainder on the last date adds $kpq^{n-1}$ to the diagonal and cannot decrease a cross term.

### Exact scalar certificate

Put $b=np$, $z=1/n$, $u=(1-p)^n$, $v=(1-p/2)^n$ and $w=(1-p)^{n-1}$. Dividing the preceding bound by $n\mu$ gives

$$\frac{1-u}{b}+c(3-8v+5u+bzw).$$

We have $0<b\le16/7$ since $f\le X/k$. For $n=1$ the policy is optimal. For $n\ge2$ the following checks the displayed expression is at least $5/8$ over **all** admissible inputs, not just a grid of horizons. In each binomial expansion use its degree-10 Taylor polynomial as an upper bound and degree 9 as a lower bound. This follows from the derivative sign on $0\le p\le1$ for integer powers; if the order exceeds the degree, the expansion is exact. The coefficient of $b^j$ in $u$ is $(-1)^j\prod_{h=0}^{j-1}(1-hz)/j!$, with $b/2$ in place of $b$ for $v$ and $h+1$ in place of $h$ for $w$. In the negative terms $-u/b$ and $-8cv$ use the upper bounds; in $5cu$ and $cbzw$ use the lower bounds. The constant term in $1-u$ cancels before division by $b$.

The resulting polynomial minus $5/8$ has degree at most ten in each variable. Split $0\le b\le16/7$ into four equal intervals and take $0\le z\le1/2$ throughout. On each rectangle express the polynomial in the tensor product Bernstein basis of degree $(10,10)$. The basis is nonnegative and sums to one. [The exact checker](check_iid_horizons.py) computes all 484 coefficients as rationals; the smallest is $7600772147/34320742753500>0$. Only the polynomial is asserted positive on this enlarged rectangle: the earlier Taylor comparison is needed only on feasible inputs with integer $n$. See the [receipt](IID-HORIZONS-RECEIPT.json).

### Why the distribution must vary for a hard sequence

For a fixed law consider a different policy: spend $X_i/(n\mu)$ capped at the remaining budget. Put $z_i=X_i/(n\mu)$. Since $0\le a_i\le z_i$, the ratio is at least $E(\sum_i a_i)^2=E[\min(1,\sum_i z_i)^2]$. By the law of large numbers and bounded convergence this tends to one. There is no uniform rate over all finite-mean laws. The [horizon-dependent upper family](IID-RARE.md) illustrates the distinction.
