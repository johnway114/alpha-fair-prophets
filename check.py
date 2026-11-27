"""Exact algebra certificates, plus one independent finite scenario-tree check."""
import json
from itertools import product

import sympy as sp


def identity(lhs, rhs):
    if sp.simplify(lhs - rhs) != 0:
        raise ValueError(f"Failed identity: {lhs} = {rhs}")


def suffix_certificate():
    # First and second moments of U, B, and E[UB]. A = U + dB.
    u, b, uu, bb, ub, d, root = sp.symbols('u b uu bb ub d root')
    raw = uu - u**2 + d**2*bb - (root-u)**2
    decomp = 2*u*(root-u-d*b) - 2*d*(ub-u*b)
    identity(sp.expand(raw-decomp).subs(root**2, uu + 2*d*ub + d**2*bb), 0)
    identity(u**2 + (root-u)**2 - root**2/2, 2*(u-root/2)**2)


def two_draw_certificates():
    s, z, t, p, M = sp.symbols('s z t p M', positive=True)
    disc = (t**2-1)**2 + 4*t**2*s**2
    matrix = sp.Matrix([[t**2, t*s], [t*s, 1]])
    identity(matrix.charpoly().discriminant(), disc)
    identity(disc, (1+t**2)**2 * (1-(1-s**2)*(2*t/(1+t**2))**2))
    identity(1-(1-s**2)*z**2-(1-(1-s)*z)**2, 2*(1-s)*z*(1-z))
    identity(1-s*(1-s)/2, sp.Rational(7,8)+(s-sp.Rational(1,2))**2/2)
    p0, p1, tail = (1-s)*(1+1/M), (s*M-1)/(M-1), (1-s)/(M*(M-1))
    identity(p0+p1+tail, 1)
    identity(p1+M*tail, s)
    identity(p1+M**2*tail, 1)
    ratio = sp.Rational(1,2)+(p0+2*s*p1+tail*sp.sqrt(disc.subs(t,M)))/4
    identity(sp.limit(ratio, M, sp.oo), 1-s*(1-s)/2)
    identity(ratio.subs(s, sp.Rational(1,2)), sp.Rational(3,4)+(sp.sqrt(M**4-M**2+1)-1)/(8*M*(M-1)))
    # Bernoulli: p times the discriminant root at the positive atom.
    identity(p**2*disc.subs({t:1/sp.sqrt(p), s:sp.sqrt(p)}), 1-2*p+5*p**2)
    identity(1-2*p+5*p**2-(p+sp.Rational(3,5))**2, 4*(p-sp.Rational(2,5))**2)


def finite_tree():
    # A deliberately asymmetric tree, including zero observations and a zero suffix.
    Q = sp.Rational
    laws = [[(0,Q(1,2)),(4,Q(1,2))], [(0,Q(7,12)),(3,Q(5,12))],
            [(0,Q(3,4)),(4,Q(1,4))], [(0,1)]]
    future = [sum(x*p for law in laws[i+1:] for x,p in law) for i in range(len(laws))]
    online = prophet = 0
    for path in product(*laws):
        prob = sp.prod(p for _,p in path)
        budget, amplitude = sp.Integer(1), 0
        for (x,_), m in zip(path, future):
            share = budget*x/(x+m) if x+m else 0
            budget -= share
            amplitude += sp.sqrt(x*share)
        total = sum(x for x,_ in path)
        if budget < 0 or amplitude**2 > total:
            raise ValueError('Path violates feasibility or prophet upper bound')
        online += prob*amplitude**2
        prophet += prob*total
    identity(prophet, Q(17,4))
    if not prophet/2 <= online <= prophet:
        raise ValueError('Tree violates half guarantee')
    return str(online/prophet)


if __name__ == '__main__':
    suffix_certificate()
    two_draw_certificates()
    print(json.dumps({'claim_status':'PROVED_UNIVERSAL',
        'domain':'Displayed polynomial identities and sharp-family moment/limit formulas only; the distributional theorems use the accompanying written proofs.',
        'four_date_tree_policy_ratio':finite_tree()}))
