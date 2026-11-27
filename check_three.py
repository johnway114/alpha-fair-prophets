"""Rational certificate against all online shares on one three-date IID law."""
from fractions import Fraction as Q
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def certificate():
    t = (0, 1, 100)
    p = (Q(101, 200), Q(49, 99), Q(1, 19800))
    mean = sum(prob * x**2 for prob, x in zip(p, t))
    s = sum(prob * x for prob, x in zip(p, t))
    require(min(p) > 0 and sum(p) == 1 and mean == 1 and s == Q(1, 2), 'law')

    second = (1, Q(3, 2), 10001)
    first = (s, Q(9, 8), 101)
    for x, v, w in zip(t, second, first):
        # v I minus the conditional two-date reward matrix is PSD.
        require(v >= max(x*x, mean) and (v-x*x)*(v-mean) >= (x*s)**2, 'suffix square')
        require(w >= 0 and w*w >= x*x+s*s, 'suffix amplitude')
    V = sum(prob*v for prob, v in zip(p, second))
    W = sum(prob*w for prob, w in zip(p, first))
    L = Q(57, 25)
    require(L >= max(1, V) and (L-1)*(L-V) >= W*W, 'first-date eigenvalue cap')
    ratio = (p[0]*V + p[1]*L + p[2]*(t[2]**2 + V))/(3*mean)
    require(ratio < Q(21, 25) < Q(7, 8), 'separation')
    return {'claim_status':'COUNTEREXAMPLE_FOUND',
            'domain':'Three independent draws from the specified three-atom law, ex-post alpha=1/2. Matrix caps bound all first and second shares; not the optimal three-date constant.',
            'ratio_upper':str(ratio), 'prophet':str(3*mean)}


if __name__ == '__main__':
    print(json.dumps(certificate()))
