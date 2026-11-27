# The same future-mean policy beats two thirds

**Theorem (unrefereed).** In the ex-post model of [Dütting, Feldman and Molina](https://arxiv.org/html/2609.21826v1#S4), at $\alpha=1/2$, for every finite horizon and every IID law on nonnegative values with finite positive mean, the future-mean policy guarantees **at least $86/125=68.8\%$** of expected prophet welfare. This strengthens the [earlier 64.255% bound](IID-FUTURE-MEAN.md) without changing a decision. If $t$ draws follow the current observation $x$ and the common mean is $\mu$, spend $x/(x+t\mu)$ of the remaining budget; spend everything at the last date. The rule requires no other knowledge of the law. Ratios below compare expectations, not expected ratios.

Normalize $EX=1$. Let $Z_j$ be the sum of square-root utilities on $j$ draws starting from one unit of budget, $m_j=EZ_j$, $Q_j=EZ_j^2$. The prophet has unnormalized expected welfare $j$, since its pathwise optimum is the sum of the observations. Write $E_*g=E[Xg(X)]$; this is a probability measure, with no mass at zero. Put $U_j=\sqrt{j/(X+j)}$, $s_j=E_*U_j^2$, and $\beta_{j+1}=EU_j$, with the last expectation under the **original** law. The fresh suffix is independent of the current draw. Squaring or averaging $(X+\sqrt j Z_j)/\sqrt{X+j}$ gives

$$m_{j+1}=E_*[(X+j)^{-1/2}]+\beta_{j+1}m_j,\qquad Q_{j+1}=(1-s_j/j)Q_j+1-s_j+2s_j m_j/\sqrt j.$$

Here $m_1=E\sqrt X=E_*X^{-1/2}$ and $Q_1=1$. Pathwise $Z_j^2\le\sum_{i=1}^jX_i$, so all these moments exist without a second moment of $X$.

## How much budget survives until a later prize?

Fix the target suffix length $t$. The earlier proof bounded the square-root multiplier $\beta_{j+1}$ using only $EX$. The improvement is to retain $s=s_t$: small effective mean also means **less budget has been spent**. In fact, for $1\le j\le t$,

$$j(1-\beta_{j+1})=E_*\frac{U_j^2}{1+U_j}\le\frac{s_j}{1+\sqrt{s_j}}\le a:=\frac{s}{1+\sqrt s}\le\tfrac12.$$

The identity rationalizes $1-U_j$. The first inequality is Jensen: $z/(1+\sqrt z)$ is increasing and concave, since its derivative $(2+\sqrt z)/(2(1+\sqrt z)^2)$ is decreasing. The last comparisons use $s_j\le s_t\le1$ for the same observation law.

For a fixed $x>0$, compare the discrete recursion to the function

$$F_x(v)=v^{-a}\int_0^v\frac{u^a}{\sqrt{x+u}}\,du=v\int_0^1\frac{z^a}{\sqrt{x+vz}}\,dz.$$

It is concave in $v>0$: each integrand factor $v/\sqrt{x+vz}$ is concave. Its derivative is $(x+v)^{-1/2}-a F_x(v)/v$. The tangent at $j$ therefore gives $F_x(j+1)\le(1-a/j)F_x(j)+(x+j)^{-1/2}$. Since $F_x(1)\le x^{-1/2}$, induction under the common size-biased law gives $m_t\ge E_*F_X(t)$. The exponent $a$ stays fixed during **this** induction; for a different target $t$ it may change.

Write $y=X/t$. After division by $\sqrt t$, the integral is $\int_0^1 z^a/\sqrt{y+z}\,dz$. Under the probability density $3\sqrt z/2$ on $[0,1]$, both $z^{a-1/2}$ and $(y+z)^{-1/2}$ are decreasing. Their covariance is nonnegative (average the product of their increments on two independent copies). Hence the integral is at least $3/[2(1+a)]$ times $\int_0^1\sqrt{z/(y+z)}\,dz$. With the same scalar constant $b$ as in the earlier proof, this yields

$$b:=\inf_{y\ge0}(1+y)\int_0^1\sqrt{z/(y+z)}\,dz,\qquad \frac{m_t}{\sqrt t}\ge\frac{3b}{2(1+a)}E_*\frac{1}{1+X/t}=\frac{3b s}{2(1+a)}.$$

## Closing the induction

The tangent to $z/(1+\sqrt z)$ at $z=4/9$ gives $1+a\le A+Ds$, where $A=79/75$ and $D=12/25$. Thus if $Q_t\ge ct$, the second-moment recursion implies

$$Q_{t+1}-c(t+1)\ \ge\ 1-c-(1+c)s+\frac{3bs^2}{A+Ds}.$$

For **two thirds alone**, no root computation is needed: minimizing $(1+y)\sqrt{z/(z+y)}$ in $y$ separately for each $z$ gives $2\sqrt{z(1-z)}$ on $[0,1/2]$ and one on $[1/2,1]$. Integrating shows $b\ge1/2+\pi/8>7/8$. Multiplying the last display by $A+Ds$ and using $c=2/3$, $b\ge7/8$, gives a quadratic with leading coefficient $73/40>0$ and discriminant $-1753/101250<0$. This proves the requested result for every horizon.

For the stronger bound take $c=86/125$ and $b\ge943/1000$. The latter comparison follows directly from the [previous scalar certificate](IID-FUTURE-MEAN.md): it establishes $8b(1-c_0)>(1+c_0)^2$ at $c_0=12851/20000$, which implies $b>943/1000$. The lower polynomial is now

$$\frac{50469}{25000}s^2-\frac{3053}{1875}s+\frac{1027}{3125},\qquad \text{discriminant }-444517/175781250<0.$$

The induction starts at $Q_1=1$. This argument works separately for every row of an IID triangular array. No claim of sharpness follows.

## A finite ceiling for this policy, not for all policies

At $n=3500$, put size-biased weights $21/50$ at $x=250$ and $29/50$ at $x=10^{16}$. The actual probability at each positive value is its weight divided by $x$; the remaining mass is at zero, so $EX=1$. On this particular law the future-mean policy gets **less than 72.7927%**. The [checker](check_two_thirds.py) rounds square roots and both recurrences upward using integers and exact fractions. Domain: only the two positive atoms contribute to $E_*$, but the zero atom contributes **one** to the multiplier $U_j$ when computing $EU_j$ on that event. Both updates use the previous moments, not an already updated one. All coefficients are nonnegative. Dividing the resulting upper bound for $Q_{3500}$ by 3500 certifies the comparison without sampling histories. A different policy may do better on this law; the [previous upper bound against all policies](IID-SPARSE.md) is a different statement.

[Verification receipt](TWO-THIRDS-RECEIPT.json) · [Internal review notes](AUDIT.md). Main integral argument: GPT-6.2 Astra lead. Finite hard law: GPT-6.2 Astra `AdverseLaws`. The earlier kernel calculation and its review are credited in [the original proof](IID-FUTURE-MEAN.md). This is an internally checked written proof with exact scalar and finite-law checks, not external review, proof-assistant formalization, or a claim of priority.
