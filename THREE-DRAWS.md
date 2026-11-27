# Three IID draws: the two-date guarantee fails

Keep the two-date assumptions: ex-post α=1/2, IID nonnegative values of finite positive mean, full information, one divisible unit. Normalize EX=1 and drop the common factor 1/9. The expected prophet welfare is 3. Write C₃ for the infimum, over common laws, of the optimal online-to-prophet ratio. We show

$$1-\frac{(1+\sqrt2)^2}{24}\ \le C_3 < \frac{21}{25} < \frac78.$$

Neither endpoint is claimed sharp. In particular the upper bound concerns **every** online policy on one explicit law, not just a policy that performed badly.

## Universal lower bound

Put $s=E\sqrt X$. On the last two dates, use the two-date optimal policy from [TWO-DRAWS.md](TWO-DRAWS.md) scaled to the remaining budget. Write $Z$ for the sum of its square-root utilities from a unit budget, $v=EZ^2$, and $w=EZ$. Then $2-s+s^2\le v\le2$ by the two-date result and the prophet bound. Also $w\ge s$: given the second value $t^2$, let $a$ be the policy's share there. Its conditional second moment is at least 1 (it could always wait for the last date). Its conditional variance is $(1-a)(1-s^2)$. Its nonnegative conditional mean is therefore at least $s$.

With first value $x$, optimizing the first share against this fixed suffix yields the largest eigenvalue of the matrix with diagonal $(x,v)$ and off-diagonal $\sqrt{x}\,w$. This is at least $x+v-(\sqrt v-w)\sqrt{x}$. Indeed the discriminant root is at least $x+v-2(\sqrt v-w)\sqrt{x}$, a nonnegative quantity: the difference of their squares is $4(\sqrt v-w)\sqrt x(\sqrt x-\sqrt v)^2\ge0$. On averaging, the online welfare is at least $1+v-s(\sqrt v-w)\ge3-(1+\sqrt2)s+2s^2$. Complete the square and divide by 3. The first share is attainable by a nonnegative top eigenvector, with the same measurability as in the two-date proof. The suffix need not be optimal for the full three-date objective.

## Finite upper certificate

Let $\sqrt X$ take values $0,1,100$ with probabilities $p_0=101/200$, $p_1=49/99$, and $p_H=1/19800$. These sum to one and give $EX=1$, $s=1/2$. Draw all three values independently from this same law.

Conditional on the entire first-date decision, normalize the remaining budget to one and let $Z$ be the resulting two-date sum of square-root utilities (zero remaining budget has no suffix contribution). Its policy may now depend on the first observation and share. The following upper bounds hold for **every** such choice:

- $EZ^2\le V=p_0+\tfrac32 p_1+10001p_H$. At the second date, the conditional eigenvalue optimum is 1 at zero and $1+s=3/2$ at one. At 10000 use the prophet bound $10000+EX$.
- $EZ\le W=\tfrac12 p_0+\tfrac98 p_1+101p_H$. Given second value $t^2$, the mean amplitude is at most $\max_a(t\sqrt a+s\sqrt{1-a})=\sqrt{t^2+s^2}$ by independence. The three rational bounds dominate those three square roots.

For first value zero the reward is at most $V$. At first value one the reward at share $a$ is at most $a+(1-a)V+2W\sqrt{a(1-a)}$. Its maximum is at most $L=57/25$, since $L\ge\max(1,V)$ and $(L-1)(L-V)\ge W^2$ (a two-by-two positive semidefinite certificate). These bounds do not assume the same policy maximizes both suffix moments. At first value 10000, Cauchy–Schwarz applied to $\sqrt{10000a}+\sqrt{1-a}Z$ gives expected squared reward at most $10000+V$. Conditioning also on any independent policy seed covers randomized policies. Consequently the ratio is at most

$$[p_0 V+p_1 L+p_H(10000+V)]/3 < 21/25.$$

[Exact arithmetic checker](check_three.py) · [receipt](THREE-RECEIPT.json).

## Next research question

What is the sharp C₃? The upper proof allows the last two decisions to maximize their mean amplitude and mean squared amplitude separately. The lower proof uses a single suffix policy even when the first allocation makes another suffix policy preferable. The natural common refinement is the **joint** feasible pair $(EZ,EZ^2)$: compute its supporting value $\sup_{\pi} E[Z_\pi^2+2uZ_\pi]$ for each $u\ge0$. Here $u$ is the amplitude already earned divided by the square root of the remaining budget. First use this on the three-atom family and certify an upper bound for every real-valued share, not a grid. Then test a distribution-free lower inequality against the same family. A matching pair of bounds proves the sharp ratio; a certified positive gap or counterexample to the proposed lower inequality identifies which direction to work on next.
