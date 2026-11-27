# Optimal continuation on the original three-date witness

**Result.** For the law in [THREE-DRAWS.md](THREE-DRAWS.md), the optimal online/prophet ratio is in $(0.8354167060949,\,0.8354167060952)$. This is a bracket on **the optimum**, not on a policy simulation. The older $617132/735075$ upper bound did not require the two continuation moments to be attained together.

**Exact policy characterization.** Write $T=\sqrt X$, $m=ET^2$ and $s=ET$. With first value $h^2$ and first share $a<1$, let $u=h\sqrt{a/(1-a)}$. On the next value $t^2$, choose a unit vector $z\ge0$ for the square roots of the two shares of the remaining budget. Maximize

$$z^TK_t z+2u\,l_t^Tz,\qquad K_t=\begin{pmatrix}t^2&ts\\ts&m\end{pmatrix},\quad l_t=(t,s)^T.$$

For $u=0$ take the nonnegative top eigenvector. For $u>0$ take $z=u(\lambda I-K_t)^{-1}l_t$, where $\lambda>\lambda_{\max}(K_t)$ is the unique root of $\|z\|=1$. Indeed $l_t$ has positive top-eigenspace projection (also at $t=0$), so the norm decreases continuously from infinity to zero. The inverse is nonnegative; completion of the square with $\lambda I-K_t\succ0$ proves global optimality. At $a=1$ there is no continuation. For $h=0$ save the entire budget. For $h>0$, putting $v=E_t[z^TK_tz]$, $w=E_t[l_t^Tz]$ at the conditional maximizers, the optimum first share solves

$$h^2-v+h\frac{1-2a}{\sqrt{a(1-a)}}w=0.$$

This is the envelope derivative of $a h^2+(1-a)v+2h\sqrt{a(1-a)}w$. The optimized value is concave in $a$: in absolute shares the objective is a sum of linear functions and nonnegative multiples of geometric means, subject to linear budget constraints. On this law with $h>0$ there is a positive-probability second-zero branch with strictly concave $\sqrt{a(1-a)}$ term, giving strict concavity; endpoints cannot maximize by that branch's infinite inward slope and concavity of the other branch terms (or by their attainable full-budget policies). These equations, with the zero and endpoint conventions above, specify the policy without a share grid.

**Primal/dual check.** For fixed $h$, denote the absolute square-root shares at a candidate tree by $(A,B_t,C_t)$, with $A^2+B_t^2+C_t^2=1$ at each branch. Its leaf reward averaged over the last draw is $(hA+tB_t)^2+2s C_t(hA+tB_t)+m C_t^2$. The checker evaluates this exactly for a rational feasible tree. An upper bound comes from the tangent plane in the **squared** shares: the three coefficients are

$$g_a=h^2+h(tB_t+sC_t)/A,\quad g_b=t^2+t(hA+sC_t)/B_t,\quad g_c=m+s(hA+tB_t)/C_t.$$

For a zero valuation we can set its share and its coefficient to zero. No other zero denominators occur in the certificate. Concavity and degree-one homogeneity imply the tangent plane is a global upper bound with zero intercept. Its maximum over the entire feasible tree for this first value is $\max(E_t g_a,E_t\max(g_b,g_c))$: the first share must be the same before the second observation. Averaging both certificates over $h$ and dividing by $3m$ proves the displayed bracket. In particular, the certificate covers arbitrary real and randomized decisions. Rational directions in [the checker](check_continuation.py) use $(2r/(1+r^2),(1-r^2)/(1+r^2))$; optimality does not depend on how those candidate numbers were found.
