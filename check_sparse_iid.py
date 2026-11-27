"""Outward-rounded block certificates for the three-value witness in IID-SPARSE.md."""
import json
from fractions import Fraction

import numpy as np


BLOCKS, GRID, ACTIONS = 32768, 96, 64
SCALE, WEIGHT = 10**9, 10**6


def ceil_div(num, den):
    return -((-num) // den)


def guard(row):
    # Checked before each update. Together with the fixed stencil bounds below,
    # this proves that the update itself fits in signed int64 before it is made.
    if row.min() < 0 or row.max() > 32 * SCALE:
        raise ArithmeticError('value outside the certified int64 range')


def upper():
    B, G, A, H, D = BLOCKS, GRID, ACTIONS, SCALE, WEIGHT
    idx = np.arange(G + 1, dtype=np.int64)
    i = idx[:, None]
    j = np.arange(A, dtype=np.int64)
    den = A*A + j*(j+1)
    u = A*(2*j+1)
    w = A*A - j*(j+1)
    total = i*den + (G-i)*(u+w)
    first = i*den + (G-i)*u
    k = np.minimum(G-1, G*first // total)
    rem = G*first - k*total

    # The potentially large weight numerators are formed with Python integers.
    # Each rounded weight <= 4D+1 since (s+r(u+w)/den)^2 <= 4 at s+r=1.
    full = total.astype(object)
    scale_den = (G*den).astype(object)**2
    left = ceil_div(D*full*(total-rem), scale_den).astype(np.int64)
    right = ceil_div(D*full*rem, scale_den).astype(np.int64)
    value = ceil_div(H*idx**2, G**2)
    rent = ceil_div(13*H*(G-idx)**2, 2*G**2)
    tail = ceil_div(25*H*(4*G-3*idx)**2, 2*B**2*G**2)

    for _ in range(B):
        guard(value)
        # Both terms together <= 2(4D+1)*32H < 2.57e17.
        post = ceil_div((left*value[k] + right*value[k+1]).max(axis=1), D)
        value += ceil_div(5*(post-value) + rent, B) + tail
    return int(value[0])


def lower():
    B, G, A, H, D = BLOCKS, GRID, ACTIONS, SCALE, WEIGHT
    idx = np.arange(G + 1, dtype=np.int64)
    i = idx[:, None]
    j = np.arange(A + 1, dtype=np.int64)
    den = A*A + j*j
    u = 2*A*j
    w = A*A - j*j
    total = i*den + (G-i)*(u+w)
    first = i*den + (G-i)*u
    k = (2*G*first + total) // (2*total)

    # H*u^2 <= 10^9*8192^2 < 6.72e16; all other stencil products are smaller.
    gain = H*u // den
    carry = D*w // den
    diagonal = H*u**2 // den**2
    cross = D*(2*u*w) // den**2
    residual = D*w**2 // den**2
    rent = 13*H // (2*B)
    prob_num, prob_den = 5*(2*B-5), 2*B**2
    mean = 0*idx
    value = 0*idx

    for _ in range(B):
        guard(mean)
        guard(value)
        no_hit = value + rent
        # Stencil multipliers carry, cross, residual are each <= D. With the
        # guards, the two-term numerator is < 65HD; either post value < 66H.
        post_mean = gain + carry*mean[k] // D
        post_value = diagonal + (cross*mean[k] + residual*no_hit[k]) // D
        best = (2*i*post_mean + (G-i)*post_value).argmax(axis=1)
        # Even the probability-weighted differences have magnitude < 66H*327655.
        mean = mean + prob_num*(post_mean[idx, best]-mean) // prob_den
        value = no_hit + prob_num*(post_value[idx, best]-no_hit) // prob_den
    return int(value[0])


def check():
    lo, hi = lower(), upper()
    if (lo, hi) != (8589093726, 8602723672):
        raise ValueError(f'unexpected fixed-point enclosure: {(lo, hi)}')
    denominator = 23 * SCALE // 2
    return {'claim_status': 'PROVED_FINITE_DOMAIN',
            'domain': 'Block certificates for the limiting optimum on the specified IID triangular array, all adaptive policies; the reduction to the Poisson problem is a written proof.',
            'blocks': BLOCKS, 'state_intervals': GRID, 'action_intervals': ACTIONS,
            'payoff_scale': SCALE, 'weight_scale': WEIGHT,
            'lower_payoff_units': lo, 'upper_payoff_units': hi,
            'lower_ratio': str(Fraction(lo, denominator)),
            'upper_ratio': str(Fraction(hi, denominator))}


if __name__ == '__main__':
    print(json.dumps(check()))
