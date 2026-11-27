# Two IID draws at ex-post α = 1/2

**Claim.** In the full-information, fractional, fixed-order model of *Fair Prophets*, the infimum of optimal online welfare divided by optimal prophet welfare is **7/8** for two independent draws from the same nonnegative, integrable, nonzero law. It is an infimum, not a minimum. No continuity or bounded-support assumption is needed.

Multiply both welfare values by four, so realized welfare is $(\sqrt{aX}+\sqrt{bY})^2$. The prophet gets $X+Y$ by Cauchy–Schwarz with equality for shares proportional to values (anything feasible works if both vanish). Online, spend the remaining $1-a$ on the second draw: welfare never decreases. Normalize $E X=E Y=1$ by scaling; put $T=\sqrt X$ and $s=E\sqrt Y=ET\in(0,1]$. Given $T=t$, the conditional reward is the Rayleigh quotient on the unit vector $(\sqrt a,\sqrt{1-a})$ of the matrix

$$\begin{pmatrix}t^2 & ts \\ ts & 1\end{pmatrix}.$$

The maximum is its largest eigenvalue: taking absolute values of any maximizing vector cannot decrease the objective. This is an attainable online value (for $t>0$ the positive maximizing direction is unique and continuous; at zero choose $a=0$). With $D_s(t)=\sqrt{(1-t^2)^2+4s^2t^2}$, the ratio to the prophet is therefore

$$R=\frac12+\frac14 E D_s(T).$$

**Lower certificate.** Give $T$ probability weight $(1+T^2)/2$ times its original weight; this defines a probability law $Q$ because $ET^2=1$. Put $Z=2T/(1+T^2)\in[0,1]$. Then $E_Q Z=s$ and $E D_s(T)=2 E_Q h_s(Z)$, where $h_s(z)=\sqrt{1-(1-s^2)z^2}$. On $[0,1]$ this function lies above its endpoint chord $1-(1-s)z$. Indeed both sides are nonnegative and the difference of their squares is $2(1-s)z(1-z)$. Hence

$$R\ge 1-\tfrac12s(1-s)=\tfrac78+\tfrac12(s-\tfrac12)^2.$$

Equality at $7/8$ would require $s=1/2$ and $Z\in\{0,1\}$ almost surely, hence $T\in\{0,1\}$ almost surely (the values are finite). But $ET^2=1$ would then force $T=1$ and $s=1$.

**Upper certificate.** For any integer $M>2$, let $T$ equal $0,1,M$ with respective probabilities $(M+1)/(2M),(M-2)/(2(M-1)),1/(2M(M-1))$. Use independent copies of $X=T^2$ at the two dates. The probabilities sum to one, $ET^2=1$ and $ET=1/2$. Since $D_{1/2}(0)=D_{1/2}(1)=1$, the exact optimal ratio is

$$R_M=\tfrac34+\frac{\sqrt{M^4-M^2+1}-1}{8M(M-1)}\le\tfrac78+\frac1{8M}.$$

The inequality uses $\sqrt{M^4-M^2+1}\le M^2$. Thus the universal lower bound cannot be increased. Each individual witness has finite support.

**Follow-on: a zero-or-prize law does not suffice.** If $P(X=1/p)=p$ and $P(X=0)=1-p$, $0<p\le1$, the eigenvalue formula gives $4R=3-p+\sqrt{1-2p+5p^2}$. The ratio is at least $9/10$ because $(1-2p+5p^2)-(p+3/5)^2=4(p-2/5)^2$, with equality at $p=2/5$. This is not a claim about all two-point laws with a positive lower atom.

**Where identical laws matter.** Keep $X=1$ deterministic and let the second draw be $Y=1/p$ with probability $p$ and zero otherwise. The same conditional matrix now has diagonal $(1,1)$ and off-diagonal $\sqrt p$. The actual ratio is $(1+\sqrt p)/2\to1/2$. Uniform shares guarantee $1/2$ on every two-draw path by monotonicity and homogeneity. Thus equal means and independence alone give a sharp $1/2$, not $7/8$. The IID proof uses the equality of both square-root moments after mean normalization.

**In fact the moment-dependent bound is sharp.** Fix any $0<s<1$. For an integer $M>1/s$, place probabilities $(1-s)(1+1/M),(sM-1)/(M-1),(1-s)/(M(M-1))$ at $T=0,1,M$. They give $ET=s$ and $ET^2=1$. The first probability tends to $1-s$, the second to $s$, and the third times $M^2$ tends to $1-s$. As $D_s(M)/M^2\to1$, it follows that $ED_s(T)\to 2(1-s)+2s^2$. This attains the lower certificate in the limit for every such $s$. At $s=1$ the only normalized law is $X=1$, and the bound is exact.
