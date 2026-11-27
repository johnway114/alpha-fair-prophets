# A sharp universal lower certificate for three IID draws

Let $T_1,T_2,T_3$ be independent draws from **any** common nonnegative law with $ET^2=1$, including discrete laws with mass at zero and unbounded laws. Write $s=ET\in(0,1]$. The payoff is $E(\sum T_i\sqrt{a_i})^2$; the expected prophet payoff is 3. At every history the nonnegative shares must sum to at most one. All losses below are in payoff units, not ratios.

There is one deterministic policy, the same for every such normalized law, whose loss is at most $\ell_*$. The certificate gives

$$0.8328529038615275 < 1-\ell_*/3 < 0.8328529038615277.$$

The inequality for each individual law is strict. The policy is exact in the limit on the three-atom family below. To conclude sharpness for the *optimal* policy requires, in addition, the matching upper certificate for all policies on that family; the universal argument alone does not give this upper certificate.

## 1. A suffix policy with two jointly controlled moments

With a unit budget and two dates left, on seeing $y$ spend $y^2/(y^2+b^2)$ for a fixed $b>0$, and spend the rest on the last date. Put $dQ(y)=y\,dP(y)/s$, a probability measure, and define

$$q_b(y)=\frac{y}{y^2+b^2},\quad k_b=1+b^2-2bs,\quad g_b(y)=\frac{y}{\sqrt{y^2+b^2}}\left(1-\frac{s}{\sqrt{y^2+b^2}+b}\right).$$

For the suffix amplitude $Z$, the pair of moments is **exactly**

$$v_b=EZ^2=2-s k_b E_Q q_b,\qquad w_b=EZ=s+s E_Q g_b.$$

Indeed, conditional on $y$, $Z=(y^2+bT_3)/\sqrt{y^2+b^2}$. Its squared-amplitude shortfall from $y^2+1$ is $k_b y q_b(y)$, and its mean less $s$ is $y g_b(y)$. These are a *joint* pair, not separate bounds attained by different policies. A past positive normalized amplitude $u$ changes the suffix objective to $v_b+2u w_b$, up to a constant. This is why the second-date knob should depend on the first draw.

## 2. Exact symmetric loss kernel

At first amplitude $t$, use share $t^2/(t^2+c^2)$, $c>0$. On the second date use the preceding proportional rule with knob $B(t)$ on the remaining budget. Its normalized past amplitude is $u=t^2/c$. We will choose $B(0)=p>0$; $B(t)$ is bounded away from zero. Conditional on $t$, the loss from the expected prophet $t^2+2$ is

$$t q_c(t)(c^2+2-2c w_{B(t)})+(1-tq_c(t))(2-v_{B(t)}).$$

Substitute the exact $v,w$ from §1. In averaging over $t$, subtract the value of this display at $t=0$ and use $E_P f=f(0)+sE_Q[(f(T)-f(0))/T]$. (The quotient at zero has no $Q$ mass.) This yields

$$3-W=E_{Q\otimes Q}H(s,t,y),\quad H=\tfrac{s}{2}\{L(t)+L(y)+s[K(t,y)+K(y,t)]\},$$

$$L(t)=k_p q_p(t)+(c^2+2-2cs)q_c(t),$$
$$K(t,y)=\frac{k_{B(t)}q_{B(t)}(y)-k_p q_p(y)}{t}-q_c(t)\{k_{B(t)}q_{B(t)}(y)+2c g_{B(t)}(y)\}.$$

Symmetrization uses the identical laws of the first two size-biased draws. $L,K$ involve the actual law only through $s$. A pointwise bound on this three-variable kernel proves a distribution-free bound without discretizing laws.

## 3. Parameter selection by the diagonal limit

Define the scalar function of five free positive variables

$$\ell(s,h,p,b,c)=s[k_p q_p(h)+(c^2+2-2cs)q_c(h)]
+s^2\left[\frac{k_b q_b(h)(1-hq_c(h))-k_p q_p(h)}h-2c q_c(h)g_b(h)\right].$$

Let $(r,h_*,p,b_*,c)$ be the unique zero of $\nabla\ell$ in the radius-$2^{-30}$ closed sup-norm box about

$$2^{-40}(513567984391,1133265226537,1062264813487,787822307865,1727299650505).$$

Existence and uniqueness are certified below. Define $\ell_*=\ell(r,h_*,p,b_*,c)$. In the actual policy use the first knob $c$ above and

$$B(t)=r+\frac{p-r}{1+D t^2},\qquad D=\frac{p-b_*}{(b_*-r)h_*^2}>0.$$

Thus $B(0)=p$, $B(h_*)=b_*$. **The knob $r$ is a fixed constant, not the actual $s$.** Approximately $(r,h_*,p,b_*,c)=(0.467087361,1.030698719,0.966124220,0.716520215,1.570969881)$. The policy spends zero on either of the first two dates if their value is zero. Its shares are measurable and pathwise feasible, and it uses no randomization.

For these fixed policy knobs, along the diagonal $H(s,t,t)=\ell(s,t,p,B(t),c)$. All first derivatives of $H$ vanish at $(r,h_*,h_*)$: the $s$ derivative vanishes by stationarity of $\ell$ with respect to $s$, and the diagonal derivative is $\ell_h+\ell_b B'(h_*)=0$. Symmetry makes the two spatial derivatives equal. At that point $H=\ell_*$. These properties persist after changing either spatial coordinate from $t$ to $x=t/(1+t)$.

## 4. Compact extension and exact sign certificate

The kernel extends smoothly to $[0,1]^3$ in $(s,x,y)$, now writing $x=t/(1+t)$ and $y=u/(1+u)$ for the two compact amplitude coordinates. To check the removable quotient in $K$, put $b=B(t)$. The exact factorization is

$$k_b q_b(u)-k_p q_p(u)=(b-p) q_p(u)\frac{(b+p-2s)u^2+2sbp-b-p}{u^2+b^2}.$$

Thus $(b-p)/t=(r-p)Dt/(1+Dt^2)$. With $n=1-x,m=1-y$, substitute

$$B=r+(p-r)\frac{n^2}{n^2+Dx^2},\quad (B-p)/t=(r-p)\frac{Dxn}{n^2+Dx^2},\quad q_c(t)=\frac{xn}{x^2+c^2n^2},$$

$$g_b(u)=\frac{y}{R}\left(1-\frac{sm}{R+bm}\right),\quad R=\sqrt{y^2+b^2m^2}.$$

All denominators are strictly positive on the *closed* cube. In particular, $g_b(\infty)=1$; it is incorrect to set this term to zero. The same substitutions yield exactly `kernel` in [the standalone certificate](check_three_sharp.py).

The certificate uses integer intervals: an endpoint is an integer times $2^{-80}$. Addition is exact; multiplication and reciprocal use integer floor/ceiling; square root uses integer square root to bound the scaled radicand. There is no floating-point assumption in any comparison. NumPy object arrays merely batch independent Python-integer calculations. First-order jets apply the ordinary product, quotient, and square-root rules to intervals; nesting them gives Hessian enclosures.

1. **Five-dimensional zero.** Let $m$ be the displayed box center, $E$ its box of radius $R=2^{-30}$, and $A=2^{-16}$ times the integer matrix `A_NUM`. For $F(z)=z-A\nabla\ell(z)$, bound each row sum $L_i=\sum_j\sup_E|\partial_j F_i|<1/25000$ and check $|F_i(m)-m_i|+R L_i<R$ for each $i$. Thus the closed box maps into itself and $F$ contracts. The norm bound also makes $A\nabla^2\ell(m)$ invertible, hence $A$ invertible. The unique fixed point is exactly the required unique zero of $\nabla\ell$ in $E$. A mean-value enclosure gives the interval for $\ell_*$. No global saddle-point assertion is needed.
2. **Strict local maximum.** In compact coordinates enclose the stationary point in the closed sup-norm box $U$ of radius $2^{-9}$ about $2^{-16}(30611,33263,33263)$. On the entire $U$ and parameter box $E$, each Gershgorin right endpoint of the Hessian of $H$ is strictly less than $-1$. Thus $H$ is strictly concave there. Its stationary point from §3 is interior and the unique maximizer on $U$.
3. **Exclude every other global maximizer.** Begin with all cubes of side $1/8$ in the unit cube. A box inside $U$ is settled. Otherwise exclude it if either the direct interval upper bound on $H$ or its centered mean-value upper bound is below the lower bound on $\ell_*$. Also exclude if some $\partial_i H$ is strictly positive and the box misses the unit cube's upper face in coordinate $i$, or strictly negative and it misses the lower face. In either case every point has a feasible direction of strict increase; this is only a test for a **global maximizer**, not a claim that the whole excluded box has value below $\ell_*$. Split each unresolved box into eight children. The numbers requiring subdivision at levels 3 through 12 are $345,535,447,386,407,409,405,383,94,0$, respectively. All boundary faces and corners are included. Compactness and steps 2–3 give $H\le\ell_*$ with equality only at $(r,x_*,x_*)$, $x_*=h_* /(1+h_*)$.

## 5. Strictness, tightness, and escape

For any admissible law, equality in the expectation would force $s=r$ and $Q=\delta_{h_*}$. Thus $T$ is supported on $\{0,h_*\}$ and $ET^2=h_*ET=h_*r<1$, a contradiction. Each individual law has strictly better welfare than the numerical infimum.

For each sufficiently large $M$, take $T\in\{0,h_*,M\}$ with

$$P(T=M)=\frac{1-rh_*}{M(M-h_*)},\qquad P(T=h_*)=\frac{rM-1}{h_*(M-h_*)},$$

and place the remaining mass at zero. These are probabilities since $r<h_*$ and $rh_*<1$, they give $ET=r$, $ET^2=1$, and their size-biased laws converge to $\delta_{h_*}$. The exact kernel is bounded and continuous on the compact cube, so the displayed policy's loss converges to $\ell_*$.

For **any** sequence of laws whose optimal rewards approach $3-\ell_*$, this policy's losses approach $\ell_*$ by squeezing. The strict, unique maximum on the compact cube implies $s_n\to r$ and the compactified size-biased $Q_n\Rightarrow\delta_{h_*}$: the kernel is separated from $\ell_*$ on the closed complement of each neighborhood of its maximizer. The original laws converge **weakly** to $(1-r/h_*)\delta_0+(r/h_*)\delta_{h_*}$; this need not hold for probabilities of singletons. Indeed $dP_n=s_n\,dQ_n/T$ away from zero, and normalized second moments give tightness. For each fixed cutoff $K>h_*$, $E[T_n^2\mathbf1_{T_n\le K}]=s_n E_{Q_n}[T_n\mathbf1_{T_n\le K}]\to r h_*$. The remaining second moment $1-rh_*$ must escape to infinity. This necessity applies to arbitrary near-worst laws, not just three-atom examples.
