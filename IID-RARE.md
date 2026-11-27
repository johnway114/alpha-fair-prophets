# A hard family with a fixed expected number of ordinary prizes

The [uniform lower bound](IID-HORIZONS.md) rules out convergence to one half. Here is an upper test against **every** online policy, including one that knows the full law. It also shows why convergence to one for each fixed law is not a uniform theorem. We give an upper bound, not the optimal policy on this family.

Fix $h,\lambda>0$. On each of $n>\max(\lambda,1)$ dates draw two independent indicators: an ordinary marker $B_i$ with probability $\lambda/n$ and a rare marker $H_i$ with probability $\epsilon=n^{-3}$. The pairs are IID. With a rare marker the prize is $h/(n\epsilon)$; otherwise it is $B_i/\lambda$. Thus the expected count of ordinary prizes tends to $\lambda$ and their total expected value tends to one. Rare prizes contribute exactly $h$ in expectation, though the probability of even one tends to zero. The expected prophet value is $1-\epsilon+h$.

**Controlling all policies.** Couple each policy to the path with the same ordinary markers but no rare markers, using the same independent random seed. Let $a_i$ be the shares on that path (the policy still believes rare prizes are possible). The ordinary part of the squared reward on paths with a rare marker is bounded above by $n/\lambda$ times the probability of any rare marker, hence its expectation is $o(1)$. The expected pure rare reward is at most $h$ by pathwise Cauchy–Schwarz. Consequently the expected cross term between rare and ordinary rewards is $o(1)$ too. The pure rare reward on paths with two or more rare markers is bounded by the sum of their rare values; its expectation is at most $h(n-1)\epsilon$. On a path with just one rare marker at $i$ the share there is at most $1-\sum_{j<i}a_j$, since the past is unchanged. Conditioning on exactly that pattern costs probability $\epsilon(1-\epsilon)^{n-1}\le\epsilon$, independently of the ordinary markers and seed. On paths with no rare marker use the ordinary-only coupled reward. Combining, and dropping the cost of allocating to zeros, gives the expected-reward upper bound

$$h+E\left[\frac1\lambda\left(\sum_i B_i\sqrt{a_i}\right)^2-h\sum_i (1-i/n)B_i a_i\right]+o(1).$$

All error estimates are uniform in the policy (for fixed $h,\lambda$). The negative term is the lost chance of collecting a later rare prize when budget is used now.

**Weighted Cauchy–Schwarz.** Put $r=h/(e^h-1)$, $d_i=r+h(1-i/n)$ and $T=\lambda^{-1}\sum_i B_i/d_i$. The positive square in the bracket is at most $T\sum_i d_i B_i a_i$. After subtracting the negative term this is at most $r+(r+h)(T-1)_+$, pathwise, since $\sum_i a_i\le1$. This even allows knowledge of the ordinary markers in advance. Independence gives the Riemann-sum limits

$$ET\to\int_0^1\frac{dt}{r+ht}=1,\qquad \operatorname{Var}T\to\frac1\lambda\int_0^1\frac{dt}{(r+ht)^2}=\frac1{\lambda r(r+h)}.$$

Use $E(Y)_+=(E|Y|+EY)/2$ with $Y=T-1$. For each fixed $h,\lambda$, the limsup of the **optimal** ratio on this triangular family is at most

$$\frac{h+r+e^{h/2}/(2\sqrt\lambda)}{1+h}.$$

For instance $h=2$, $\lambda=100$ gives less than $0.817$, despite two thirds of the limiting expected value coming from events that are almost never seen. For each fixed $\lambda$ these are admissible laws at all sufficiently large $n$. Thus the minimax $C_n$ has $\limsup_n C_n\le(h+r)/(1+h)$ by taking the infimum of the upper bounds over $\lambda$ **after** taking the horizon limit. Choosing $h=9/5$ gives $\limsup_n C_n\le 9/[14(1-e^{-9/5})]<0.77017$. This decimal comparison follows already by lower bounding $e^{9/5}$ by its positive Taylor sum through degree 11. There is no assumption that $C_n$ is monotone or has a limit. In particular the lower and upper estimates do not determine the sharp uniform constant.

### An exactly solvable two-value benchmark

Keep the same rare mechanism, but give an ordinary value of $1/n$ on **every** nonrare date. This is a different IID triangular array, not a Poisson approximation to a fixed-$\lambda$ model. In this case the limiting optimal ratio is **exactly** $h/[(1+h)(1-e^{-h})]$. In particular $h=9/5$ gives an explicit single sequence realizing the quoted ceiling, not just a bound obtained by taking an infimum over arrival rates.

Indeed, on the no-rare path let $v_i$ be the square root of the share at $i$. Conditional on a policy's random seed this is a deterministic vector with $\sum v_i^2\le1$. The preceding single-rare calculation gives, up to $o(1)$ uniformly, the upper numerator $h+(\sum_i v_i)^2/n-h\sum_i(1-i/n)v_i^2$, maximized over these vectors. Conversely any nonnegative such vector is feasible: follow the schedule $v_i^2$ until a rare prize appears, then spend the remainder there. Keeping just the no-rare reward and the single-rare diagonal terms gives the same expression up to $o(1)$: the omitted probability factors are $(1-\epsilon)^n$ and $(1-\epsilon)^{n-1}$ and both costs are bounded. In this case even the total ordinary value on any path is at most one.

Let $r_n>0$ be the unique solution of $n^{-1}\sum_i[r_n+h(1-i/n)]^{-1}=1$. Existence and uniqueness follow by strict decrease from infinity to zero. Weighted Cauchy–Schwarz bounds the maximized quadratic term by $r_n$; equality holds for a unit vector proportional to $1/[r_n+h(1-i/n)]$. For any fixed positive trial root the sum converges to the integral above; testing on either side of $r$ gives $r_n\to r$. This proves the claim for the two-value family. It does not prove that two-value laws are worst among all IID laws.
