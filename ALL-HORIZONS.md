# A sharp ex-post guarantee at α = 1/2

**Claim.** For each fixed horizon $n\ge2$, the full-information competitive ratio is exactly $1/2$ over independent, nonnegative integrable values of positive total mean. The lower bound needs only the future means. Independence does not mean the distributions are identical.

Multiply the paper's ex-post welfare by $n^2$, obtaining $(\sum_i\sqrt{a_i X_i})^2$. Its pathwise prophet optimum is $\sum_i X_i$, by Cauchy–Schwarz, attained with shares proportional to values whenever their sum is positive. Thus the benchmark after expectation is $M_1$, where $M_i=\sum_{j=i}^n E X_j$ and $M_{n+1}=0$.

**Policy.** On observing $X_i=x$, spend the fraction $x/(x+M_{i+1})$ of the remaining budget, with $0/0=0$. These fractions lie in $[0,1]$, so the budget is respected on every path. Let $Z_i$ denote the sum of the square-root utilities produced on the suffix starting at $i$ from a fresh unit budget. An initial budget $b$ multiplies this sum by $\sqrt b$. Pathwise, $Z_i^2\le\sum_{j=i}^nX_j$, hence $E Z_i\le\sqrt{M_i}$ and every variance used below is finite.

**Suffix invariant.** We show $\operatorname{Var}(Z_i)\ge(\sqrt{M_i}-E Z_i)^2$. When $M_{i+1}=0$ the future values vanish almost surely and $Z_i=\sqrt{X_i}$. Writing $m=E Z_i$, the difference between the two sides is $2m(\sqrt{M_i}-m)\ge0$. This also supplies the base at the last date.

If $M=M_{i+1}>0$, write $Z=Z_{i+1}$ and $d=\sqrt M-E Z\ge0$. Define $A=\sqrt{X_i+M}$, $B=\sqrt M/A$, and $U=A-dB$. The policy and suffix scaling give

$$Z_i=X_i/A+BZ=U+B(Z-E Z).$$

Independence makes $U=E[Z_i\mid X_i]\ge0$. Total variance and induction give $\operatorname{Var}(Z_i)\ge\operatorname{Var}(U)+d^2 E B^2$. Also $U$ is increasing in $X_i$ while $B$ is decreasing: multiplying their increments on two independent copies and averaging gives $\operatorname{Cov}(U,B)\le0$. Since $A=U+dB$ and $E A^2=M_i$, expansion gives

$$\operatorname{Var}(U)+d^2 E B^2-(\sqrt{M_i}-EU)^2=2 EU(\sqrt{M_i}-EA)-2d\operatorname{Cov}(U,B)\ge0.$$

The last sign uses Cauchy–Schwarz, $EA\le\sqrt{M_i}$. This proves the invariant. Consequently $E Z_1^2\ge(EZ_1)^2+(\sqrt{M_1}-E Z_1)^2\ge M_1/2$.

**Matching obstruction.** Take $X_1=1$, $X_2=1/p$ with probability $p\in(0,1)$ and zero otherwise; all subsequent values are zero. Given first share $a$, putting all remaining budget on date two is optimal. The expected unnormalized welfare is $1+2\sqrt{pa(1-a)}\le1+\sqrt p$, with equality at $a=1/2$. The prophet value is $2$. Thus not even full knowledge of the laws can guarantee more than $1/2$ uniformly in $p$. Appending zeros does not change the ratio because the common normalization cancels.
