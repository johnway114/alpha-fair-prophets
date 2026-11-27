# A uniform IID guarantee above 64% by induction

**Result (unrefereed).** For every finite horizon $n$, the same [future-mean policy](ALL-HORIZONS.md) guarantees more than **0.64255** of the expected ex-post prophet welfare at $\alpha=1/2$ on every IID law of finite positive mean. No second moment of the observations, lower bound on positive prizes, or fixed law across horizons is required. This is a lower bound, not the sharp constant. We also have a [different policy with a stationary fraction rule](IID-HORIZONS.md).

Normalize $EX=1$ by dividing the observations by their common mean. With $t$ draws to come after seeing $x$, spend the fraction $x/(x+t)$ of the remaining budget; spend all at the last date, including if the last prize is zero. In original units, the denominator is $x+t\mu$. The expected prophet welfare before the common normalization factor is $n$. Write $Z_t$ for the sum of square-root utilities over $t$ observations starting with one unit of budget, and $m_t=EZ_t$, $Q_t=EZ_t^2$. A suffix with remaining budget $R$ contributes $\sqrt R$ times its fresh-budget utility. Pathwise Cauchy–Schwarz gives $Z_t^2\le\sum_{j=1}^t X_j$.

### A first moment that controls the cross term

Let $s_t=E[tX/(X+t)]$ and define

$$b=\inf_{y\ge0}(1+y)\int_0^1\sqrt{u/(u+y)}\,du.$$

We claim $m_t\ge b\sqrt t\,s_t$. Let $v_j=E[X/\sqrt{X+j-1}]$ with $v_1=E\sqrt X$. For $j\ge2$ the normalized reward recursion gives $m_j=v_j+\beta_j m_{j-1}$ with $\beta_j=E\sqrt{(j-1)/(X+j-1)}\ge\sqrt{(j-1)/j}$ by convexity and $EX=1$. The suffix is independent of the current observation. Unrolling the recursion telescopes the products of these lower bounds. Since all the observations have the **same law**, we may put the resulting sum inside one expectation. Enlarging each denominator and using a right-endpoint Riemann sum for an increasing function gives

$$\frac{m_t}{\sqrt t}\ \ge\ E\left[\frac Xt\sum_{j=1}^t\sqrt{\frac{j}{X+j}}\right]\ \ge\ E\left[X\int_0^1\sqrt{\frac{u}{X/t+u}}\,du\right]\ \ge\ b\,E\frac X{1+X/t}.$$

Endpoint conventions have no effect on the integral and zero observations contribute zero throughout.

### Second-moment induction

With $t$ draws after the current one, the new root utility is $(X+\sqrt t\,Z_t)/\sqrt{X+t}$. Squaring and using independence gives exactly

$$Q_{t+1}=(1-s_t/t)Q_t+1-s_t+2s_t m_t/\sqrt t.$$

If $Q_t\ge ct$, the excess over $c(t+1)$ at the next step is at least $1-c-(1+c)s_t+2b s_t^2$. This quadratic is nonnegative on the entire real line provided $(1+c)^2\le8b(1-c)$. The base is $Q_1=1$. Thus the policy guarantees $c_*=4\sqrt{b(1+b)}-4b-1$ at every horizon. In particular IID improves on the sharp non-identical bound of one half by more than fourteen percentage points.

### Pinning the one-dimensional minimum

The minimized function for $y>0$ is $(1+y)^{3/2}-y(1+y)\operatorname{arsinh}(1/\sqrt y)$, by integration. Its derivative is $(1+2y)g(y)$ where $g(y)=2\sqrt{1+y}/(1+2y)-\operatorname{arsinh}(1/\sqrt y)$. Since

$$g'(y)=\frac{1-2y}{2y\sqrt{1+y}(1+2y)^2},\qquad g(0+)=-\infty,\qquad g(\infty)=0,$$

$g$ has exactly one zero $y_*$, in $(0,1/2)$: on $(1/2,\infty)$ it decreases strictly to zero. Substituting at the zero yields $b=(1+y_*)^{3/2}/(1+2y_*)$. This last expression decreases on $(0,1/2)$. To avoid relying on a numerical root, take $Y=17487/100000$, $c_0=12851/20000$. The [checker](check_iid_horizons.py) proves two rational comparisons:

1. A lower Taylor bound for $\exp(2\sqrt{1+Y}/(1+2Y))$ exceeds an upper bound for $(1+\sqrt{1+Y})/\sqrt Y$. Hence $g(Y)>0$ and $y_*<Y$.
2. $64(1-c_0)^2(1+Y)^3>(1+c_0)^4(1+2Y)^2$. Hence $8b(1-c_0)>(1+c_0)^2$, so $c_*>0.64255$.

The [receipt](IID-HORIZONS-RECEIPT.json) checks the numerical inequalities with exact integers and rationals. The integral, repeated use of the identical law, and induction are a written argument by the GPT-6.2 Astra worker `UniformControl`, not results of a finite horizon sweep or formal proof assistant.
