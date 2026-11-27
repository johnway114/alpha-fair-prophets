# Three IID fair-prophet draws: a sharp constant via a compact certificate

**Model.** Three independent draws from one known nonnegative law, positive finite mean, fixed order, irrevocable fractional allocations from a unit budget. Evaluate expected realized $\alpha$-fair welfare at $\alpha=1/2$, not welfare of expected utilities. Write $T=\sqrt{X/EX}$ and $s=ET$, so $ET^2=1$ and $0<s\le1$. Removing the common normalization, the reward is $(\sum T_i\sqrt{a_i})^2$; by Cauchy–Schwarz the prophet has expected reward 3. The constant is an infimum over laws of the optimal online reward divided by 3.

**Characterization.** Define $q_d(t)=t/(t^2+d^2)$, $k_d=1+d^2-2ds$, and

$$g_d(t)=\frac{t}{\sqrt{t^2+d^2}}\left(1-\frac{s}{\sqrt{t^2+d^2}+d}\right).$$

For positive $s,h,p,b,c$, set

$$\ell=s[k_p q_p(h)+(c^2+2-2cs)q_c(h)]+s^2\left[\frac{k_bq_b(h)-k_pq_p(h)}h-q_c(h)(k_bq_b(h)+2c g_b(h))\right].$$

Let $\theta_*=(s_*,h_*,p_*,b_*,c_*)$ be the isolated zero of all five first derivatives of $\ell$ near $(0.46708736,1.03069872,0.96612422,0.71652021,1.57096988)$, as specified by the certificate below. The sharp ratio is $1-\ell(\theta_*)/3$, approximately **0.8328529**. The strength of this statement is the matching minimax characterization, not the precision of the decimal. The proof uses a bounded real-variable computation, not a search over finitely many distributions.

## Lower direction: one policy, every distribution

The policy uses the positive parameters $p,b,c$ from $\theta_*$ and a smooth interpolation $B$ for the second decision. In the following display all parameters are fixed at the root, including $r=s_*$ (not the test law's $s$):

$$d=\frac{p-b}{(b-r)h_*^2},\qquad B(t)=r+\frac{p-r}{1+d t^2}.$$

At date one spend the fraction $t^2/(t^2+c^2)$ of the unit budget. At date two spend the fraction $y^2/(y^2+B(t)^2)$ of the remaining budget, where $t,y$ are the first two observed square-root values. Spend the rest at date three. In particular $B(0)=p$ and $B(h_*)=b$. This policy needs the common mean to normalize observations but no other information about the input law.

Let $P$ be the law of $T$ and define the size-biased probability $dQ(t)=t\,dP(t)/s$. For any fixed second-stage denominator $D>0$, the unit-budget suffix amplitude $Z$ is $(y^2+D T_3)/\sqrt{y^2+D^2}$. Using $ET_3=s, ET_3^2=1$, direct integration gives

$$EZ^2=2-s\int k_Dq_D(y)\,dQ(y),\qquad EZ=s+s\int g_D(y)\,dQ(y).$$

For the first observation $t$ use $D=B(t)$. The full amplitude is $(t^2+cZ)/\sqrt{t^2+c^2}$. Define

$$L(t)=k_pq_p(t)+(c^2+2-2cs)q_c(t),$$
$$K(t,y)=\frac{k_{B(t)}q_{B(t)}(y)-k_pq_p(y)}{t}-q_c(t)\big[k_{B(t)}q_{B(t)}(y)+2c g_{B(t)}(y)\big],$$
$$H(s,t,y)=\tfrac s2\{L(t)+L(y)+s[K(t,y)+K(y,t)]\}.$$

Expanding the square and inserting the two suffix moments gives the exact expected loss from the prophet: $3-E[\mathrm{reward}]=\int H(s,t,y)\,dQ(t)dQ(y)$. In the term averaged against $dP(t)$ use $Ef(T)=f(0)+s\int (f(t)-f(0))/t\,dQ(t)$; the constant $k_pq_p(y)$ is essential even when $P$ has an atom at zero. Independence and identical laws justify the product of the *same* size-biased law and the symmetrization. The apparent singularity in $K$ at zero is removable because $B(t)-p=O(t^2)$.

The computer-assisted lemma below gives $H(s,t,y)\le\ell(\theta_*)$ for all $s\in[0,1]$, $t,y\in[0,\infty]$. This is stronger than merely checking the bound on realizable size-biased laws. Integration proves the universal lower direction.

## Upper direction: no policy improves the constant

Set $s=s_*,h=h_*$. For $M$ sufficiently large put masses $(sM-1)/(h(M-h))$ and $(1-sh)/(M(M-h))$ at $T=h$ and $T=M$, and the remaining mass at zero. These are valid: $0<s<h$, $sh<1$. They give $ET=s$ and $ET^2=1$. The ordinary atom has limiting probability $s/h$ and the rare atom carries limiting second moment $1-sh$. Under $Q$ the mass of the rare atom instead tends to zero. The bounded continuous kernel therefore makes the policy's limiting loss $H(s,h,h)=\ell(\theta_*)$. This alone would not bound the **optimal** online reward. Here is the missing optimality argument.

Without loss, spend zero on a zero input, and spend the remainder on the last date. Let $a$ be the first share at $h$. Let $e_0$ and $e_h$ be the **absolute** second shares at $h$ after first observations $0$ and $h$, respectively: $0\le a,e_0\le1$ and $0\le e_h\le1-a$. These describe every decision on ordinary prefixes. Write $a_0=0$, $a_h=a$, $b_{i0}=0$, $b_{ih}=e_i$, $c_{ij}=1-a_i-b_{ij}$, $P_0=1-s/h$, $P_h=s/h$, and $R=1-sh$. For a fixed ordinary tree, **optimizing** its rare branches gives the following limiting unnormalized reward, uniformly in the ordinary shares. For arbitrary rare-branch choices it is only a limiting upper bound:

$$J=R+R\sum_{i=0,h}P_i(1-a_i)+\sum_{i,j=0,h}P_iP_j\left[(i\sqrt{a_i}+j\sqrt{b_{ij}})^2+2s\sqrt{c_{ij}}(i\sqrt{a_i}+j\sqrt{b_{ij}})+c_{ij}\right].$$

Indeed on a rare first observation the conditional prophet upper bound is $M^2+2$ and spending everything gives $M^2$. On ordinary-first, rare-second paths the leading reward is at most $(1-a_i)M^2+O(M+1)$, uniformly: use the two-date prophet bound $(1-a_i)(M^2+T_3^2)$ on the suffix square and Cauchy–Schwarz on the bounded prefix cross term. Spending all remaining at the rare observation achieves the leading term. The rare probability is $O(M^{-2})$, so all these errors vanish. On both-ordinary prefixes the displayed conditional reward is exact with moments $s,1$, even if date three is rare. Convergence of the ordinary probabilities is uniform in the bounded shares. Thus the limit of the optimal rewards is $\max J$, and no assumption about exchanging a pointwise limit with an unconstrained optimizer is needed.

$J$ is concave in $(a,e_0,e_h)$: expand each square and cross term into affine terms and nonnegative multiples of geometric means of nonnegative affine shares. In the interior parameterize $a=h^2/(h^2+c^2)$, $e_0=h^2/(h^2+p^2)$, $e_h=(1-a)h^2/(h^2+b^2)$. This smooth change of variables has a smooth inverse. In a neighborhood of the root, the policy with these parameters has limiting welfare $3-\ell(s,h,p,b,c)$: the same diagonal kernel calculation applies, and its shares at a rare observation tend uniformly to spending the remainder (the denominators are bounded). Thus the derivatives of $J$ vanish at the policy from $\theta_*$ by stationarity in $p,b,c$. Concavity makes this a global maximum on the closed feasible set. This proves the matching upper direction against **all** policies. Randomizing over policies cannot increase a fixed-law optimum.

## How to verify the compact inequality

1. Isolate a zero of $\nabla\ell$ in the stated five-dimensional box, with $0<s_*<h_*$, $s_*h_*<1$, $s_*<b_*<p_*$ and $c_*>0$.
2. With parameters enclosing that same zero, compactify $t,y$ via $x=t/(1+t),z=y/(1+y)$. Prove strict negative definiteness of the Hessian of $H$ in a box around $(s_*,x_*,x_*)$, $x_*=h_*/(1+h_*)$. The center is stationary **exactly**: on the diagonal, $H=\ell(s,h,p,B(h),c)$, so both the direct $h$ derivative and the $B'(h)$ term vanish by stationarity of $\ell$; symmetry splits the diagonal derivative equally between the two coordinates. The $s$ derivative also vanishes with the policy held fixed.
3. Exclude every other potential global maximizer: on each remaining box either an integer interval upper bound is below the critical value, or a derivative has a strict sign in a feasible ascent direction. The latter test need not bound all values on that box. [Full formulas and certificate protocol](THREE-SHARP-KERNEL.md) · [integer interval checker](check_three_sharp.py) · [receipt](SHARP-RECEIPT.json).

The unique kernel maximizer implies nonattainment: equality would force $s=s_*$ and $Q=\delta_{h_*}$, which for a law with finite second moment forces $ET^2=s_*h_*<1$, a contradiction. More strongly, along every sequence approaching the worst ratio a fraction $1-s_*h_*$ of the normalized second moment escapes above every fixed cutoff greater than $h_*$ ([derivation](THREE-SHARP-KERNEL.md#5-strictness-tightness-and-escape)). No assertion about four dates or another fairness parameter follows.
