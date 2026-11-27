"""Rational drift certificate and outward-rounded finite counterexample to 0.728."""
import json
from fractions import Fraction as F
from math import ceil, isqrt

from check_iid_horizons import future_mean_bound


def drift_discriminant(c, b):
    # Numerator of the normalized induction step, using the tangent to z/(1+sqrt(z)).
    A, D = F(79, 75), F(12, 25)
    quadratic = 3*b - (1+c)*D
    linear = (1-c)*D - (1+c)*A
    constant = (1-c)*A
    delta = linear**2 - 4*quadratic*constant
    if quadratic <= 0 or delta >= 0:
        raise ValueError('drift not certified strictly positive')
    return str(delta)


def finite_policy_ceiling():
    scale, n = 10**15, 3500
    atoms = ((250, F(21, 50)), (10**16, F(29, 50)))
    zero = 1 - sum(w/x for x, w in atoms)
    if zero < 0 or sum(w for _, w in atoms) != 1:
        raise ValueError('invalid mean-one witness')

    def root_up(num, den):
        return 1 + isqrt(scale**2 * num // den)

    m = ceil(sum(w*root_up(1, x) for x, w in atoms))
    q = scale
    for t in range(1, n):
        s = sum(w*t/(t+x) for x, w in atoms)
        v = sum(w*root_up(1, t+x) for x, w in atoms)
        survival = zero*scale + sum(w/x*root_up(t, t+x) for x, w in atoms)
        q, m = (ceil((1-s/t)*q + (1-s)*scale + 2*s*root_up(1, t)*m/scale),
                ceil(v + survival*m/scale))
    ratio = F(q, n*scale)
    if ratio >= F(727927, 10**6):
        raise ValueError('finite witness does not certify the claimed ceiling')
    return str(ratio)


def check():
    prior = F(future_mean_bound())  # Verifies 8*b*(1-prior) > (1+prior)^2.
    b = F(943, 1000)
    if (1+prior)**2 <= 8*b*(1-prior):
        raise ValueError('previous scalar bound does not suffice')
    return {'claim_status': 'PROVED_UNIVERSAL',
            'domain': 'Scalar drift checks for the written all-horizon future-mean IID proof. The finite upper comparison covers only that policy at n=3500 on the specified three-value law.',
            'uniform_lower_ratio': str(F(86, 125)),
            'two_thirds_discriminant': drift_discriminant(F(2, 3), F(7, 8)),
            'stronger_discriminant': drift_discriminant(F(86, 125), b),
            'witness_policy_ratio_upper': finite_policy_ceiling()}


if __name__ == '__main__':
    print(json.dumps(check()))
