"""Exact interval certificate for the sharp three-IID-draw loss; see THREE-SHARP-KERNEL.md.

Run with: python3 check_three_sharp.py  (requires NumPy; do not use -O).
NumPy batches independent boxes in dtype=object arrays of Python integers.
All acceptance decisions are integer comparisons. No floating-point arithmetic,
solver, tolerance heuristic, truncation of the support, or sampled extrema.
"""
import json
from itertools import product
from math import isqrt

import numpy as np


S = 1 << 80  # Numerators of interval endpoints use common denominator S.
array_isqrt = np.frompyfunc(isqrt, 1, 1)


class I:
    """An interval [l/S, h/S]; each endpoint is an int or an array of ints."""
    def __init__(self, l, h=None):
        self.l = l
        self.h = l if h is None else h

    def __neg__(a):
        return I(-a.h, -a.l)

    def __add__(a, b):
        if isinstance(b, Jet):
            return NotImplemented
        b = interval(b)
        return I(a.l + b.l, a.h + b.h)

    __radd__ = __add__

    def __sub__(a, b):
        return a + (-b)

    def __rsub__(a, b):
        return (-a) + b

    def __mul__(a, b):
        if isinstance(b, Jet):
            return NotImplemented
        b = interval(b)
        x, y, z, w = a.l*b.l, a.h*b.l, a.l*b.h, a.h*b.h
        mn, mx = (np.minimum, np.maximum) if isinstance(x, np.ndarray) else (min, max)
        return I(mn(mn(x, y), mn(z, w)) // S, -((-mx(mx(x, y), mx(z, w))) // S))

    __rmul__ = __mul__

    def inv(a):
        assert np.all(a.l * a.h > 0), 'division by interval containing zero'
        return I(S*S // a.h, -((-S*S) // a.l))

    def __truediv__(a, b):
        if isinstance(b, Jet):
            return NotImplemented
        return a * interval(b).inv()

    def __rtruediv__(a, b):
        return a.inv() * b

    def root(a):
        assert np.all(a.l >= 0), 'negative square-root argument'
        f = array_isqrt if isinstance(a.l, np.ndarray) else isqrt
        return I(f(S*a.l), f(S*a.h) + 1)


def interval(a):
    if isinstance(a, I):
        return a
    assert isinstance(a, int)
    return I(a*S)


class Jet:
    """Value and coordinate derivatives; nest twice for the Hessian."""
    def __init__(self, v, g):
        self.v, self.g = v, g

    def __neg__(a):
        return Jet(-a.v, [-u for u in a.g])

    def __add__(a, b):
        if isinstance(b, Jet):
            return Jet(a.v+b.v, [u+v for u, v in zip(a.g, b.g)])
        return Jet(a.v+b, a.g)

    __radd__ = __add__

    def __sub__(a, b):
        return a + (-b)

    def __rsub__(a, b):
        return (-a) + b

    def __mul__(a, b):
        if isinstance(b, Jet):
            return Jet(a.v*b.v, [u*b.v + v*a.v for u, v in zip(a.g, b.g)])
        return Jet(a.v*b, [u*b for u in a.g])

    __rmul__ = __mul__

    def __truediv__(a, b):
        if isinstance(b, Jet):
            v = a.v/b.v
            return Jet(v, [(u-v*t)/b.v for u, t in zip(a.g, b.g)])
        return Jet(a.v/b, [u/b for u in a.g])

    def __rtruediv__(a, b):
        v = b/a.v
        return Jet(v, [-v*u/a.v for u in a.g])

    def root(a):
        v = a.v.root()
        return Jet(v, [u/(2*v) for u in a.g])


def variables(values):
    return [Jet(v, [interval(int(i == j)) for j in range(len(values))]) for i, v in enumerate(values)]


def diagonal(s, h, p, b, c):
    """The escaped-family loss at the middle amplitude h, in five free variables."""
    def q(t, v):
        return t/(t*t+v*v)

    def k(v):
        return 1+v*v-2*v*s

    r = (h*h+b*b).root()
    g = (h/r)*(1-s/(r+b))
    qc = q(h, c)
    return (s*(k(p)*q(h,p)+(c*c+2-2*c*s)*qc)
            + s*s*((k(b)*q(h,b)*(1-h*qc)-k(p)*q(h,p))/h - 2*c*qc*g))


def kernel(s, x, y, params):
    """Symmetrized loss, compact coordinates x=t/(1+t), y=u/(1+u)."""
    r, h, p, b, c = params
    d = (p-b)/((b-r)*h*h)

    def ordered(x, y):
        n, m = 1-x, 1-y
        xx, nn, yy, mm = x*x, n*n, y*y, m*m
        bx = r+(p-r)*nn/(nn+d*xx)
        diff = (r-p)*d*x*n/(nn+d*xx)  # (B(t)-p)/t, including its limits
        qc, qp = x*n/(xx+c*c*nn), x*n/(xx+p*p*nn)
        dy = yy+bx*bx*mm
        ry = dy.root()
        qpy = y*m/(yy+p*p*mm)
        L = (1+p*p-2*p*s)*qp+(c*c+2-2*c*s)*qc
        K = (diff*qpy*((bx+p-2*s)*yy+(2*s*bx*p-bx-p)*mm)/dy
             - qc*((1+bx*bx-2*bx*s)*y*m/dy+2*c*y/ry*(1-s*m/(ry+bx*m))))
        return L+s*K

    return (s/2)*(ordered(x,y)+ordered(y,x))


def abs_bound(a):
    return max(-a.l, a.h)


# Exact center, radius, and inverse-Hessian preconditioner, in (s,h,p,b,c) order.
CENTER = (513567984391, 1133265226537, 1062264813487, 787822307865, 1727299650505)
M = [I(u*(S >> 40)) for u in CENTER]
RADIUS = S >> 30
PARAMS = [I(u.l-RADIUS, u.h+RADIUS) for u in M]
A_NUM = ((-16372, 10104, -12960, -19379, 8421),
         (10104, -103266, 111450, 82059, 101269),
         (-12960, 111450, 393263, -90079, -106845),
         (-19379, 82059, -90079, 247793, -26606),
         (8421, 101269, -106845, -26606, 380760))


def stationary():
    """Contraction u -> u-A grad(diagonal)(u) inside PARAMS."""
    A = [[I(a*(S >> 16)) for a in row] for row in A_NUM]
    hess = diagonal(*variables(variables(PARAMS)))
    grad = diagonal(*variables(M)).g
    for i, row in enumerate(A):
        offset = abs_bound(sum(row[k]*grad[k] for k in range(5)))
        defect = [int(i == j)-sum(row[k]*hess.g[k].g[j] for k in range(5)) for j in range(5)]
        lipschitz = sum(map(abs_bound, defect))
        assert 25000*lipschitz < S
        assert S*offset + RADIUS*lipschitz < S*RADIUS
    # Mean-value enclosure is much sharper than evaluating the expression on PARAMS.
    loss = diagonal(*M)
    for g in diagonal(*variables(PARAMS)).g:
        loss += I(-RADIUS, RADIUS)*g
    return loss


LOCAL_CENTER = [a*(S >> 16) for a in (30611, 33263, 33263)]
LOCAL = [I(u-(S >> 9), u+(S >> 9)) for u in LOCAL_CENTER]


def local_maximum():
    r, h, *_ = PARAMS
    x = h/(1+h)
    for v, box in zip((r,x,x), LOCAL):
        assert box.l < v.l <= v.h < box.h
    hess = kernel(*variables(variables(LOCAL)), PARAMS)
    for i, row in enumerate(hess.g):
        upper = row.g[i].h + sum(abs_bound(u) for j, u in enumerate(row.g) if i != j)
        assert upper < -S  # Strict negative definiteness by Gershgorin.


def global_maximum(loss):
    # Cover [0,1]^3. Every candidate for a global maximum outside LOCAL
    # must satisfy one-sided derivative conditions even on the cube boundary.
    level = 3
    stats = []
    cells = np.indices((8,8,8)).reshape(3,-1).astype(object)
    while cells.shape[1]:
        assert level <= 12, 'unresolved boxes'
        width = S >> level
        box = [I(i*width, (i+1)*width) for i in cells]
        inside = np.logical_and.reduce([(b.l >= a.l) & (b.h <= a.h) for b, a in zip(box, LOCAL)])
        H = kernel(*variables(box), PARAMS)
        mid = [I((b.l+b.h)//2) for b in box]
        centered = kernel(*mid, PARAMS)
        excluded = np.zeros(cells.shape[1], dtype=bool)
        for g, b in zip(H.g, box):
            centered += I(np.maximum(-g.l, g.h))*I(width//2)
            excluded |= ((g.h < 0) & (b.l > 0)) | ((g.l > 0) & (b.h < S))
        keep = (~inside) & (~excluded) & (np.minimum(centered.h, H.v.h) >= loss.l)
        stats.append({'level': level, 'visited': cells.shape[1], 'subdivided': int(keep.sum())})
        base = cells[:,keep]*2
        cells = np.concatenate([base + np.array(shift,dtype=object)[:,None]
                                for shift in product((0,1), repeat=3)], axis=1)
        level += 1
    return stats


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run with assertions enabled')
    loss = stationary()
    local_maximum()
    stats = global_maximum(loss)
    print(json.dumps({
        'claim_status': 'PROVED_UNIVERSAL',
        'domain': ('Three IID nonnegative draws with E[T^2]=1, ex-post alpha=1/2. '
                   'Universal proportional-policy lower bound; uniqueness of the '
                   'maximizer of its compact loss kernel. The matching optimal-policy '
                   'upper bound on the escaping family is a separate analytic argument.'),
        'loss_interval_numerators': [loss.l, loss.h],
        'loss_interval_denominator': S,
        'guarantee_interval_numerators': [3*S-loss.h, 3*S-loss.l],
        'guarantee_interval_denominator': 3*S,
        'visited': sum(entry['visited'] for entry in stats),
        'remaining': 0,
        'subdivision': stats,
    }))
