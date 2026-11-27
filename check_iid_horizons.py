"""Certify the continuum inequality in IID-HORIZONS.md using rational Bernstein coefficients."""
import json
from fractions import Fraction as F
from math import comb, factorial, isqrt


ORDER = 10
C = F(7, 16)


def binomial_terms(offset, degree):
    """Coefficients of b^j in (1-bz)^(1/z-offset), as polynomials in z."""
    row = [F(1)]
    for j in range(degree + 1):
        yield j, row
        row = [((j + offset) * x - y) / (j + 1)
               for x, y in zip([F(0)] + row, row + [F(0)])]


def lower_polynomial():
    terms = [[F(0) for _ in range(ORDER + 1)] for _ in range(ORDER + 1)]
    terms[0][0] = 3 * C - F(5, 8)
    for j, row in binomial_terms(0, ORDER):
        for h, a in enumerate(row):
            if j:  # (1-u_upper)/b
                terms[j - 1][h] -= a
            terms[j][h] -= 8 * C * a / 2**j  # -8c v_upper
            if j < ORDER:
                terms[j][h] += 5 * C * a  # +5c u_lower
    for j, row in binomial_terms(1, ORDER - 1):
        for h, a in enumerate(row):
            terms[j + 1][h + 1] += C * a  # +cbz w_lower
    return terms


def monomials_on_interval(lo, hi):
    """Entry [i][j]: Bernstein coefficient i of x^j on [lo,hi]."""
    return [[sum(F(comb(j, s) * comb(i, s), comb(ORDER, s))
                 * lo**(j - s) * (hi - lo)**s for s in range(min(i, j) + 1))
             for j in range(ORDER + 1)] for i in range(ORDER + 1)]


def future_mean_bound():
    y, c = F(17487, 100000), F(12851, 20000)
    scale = 10**10

    def sqrt_lo(x):
        return F(isqrt(x.numerator * scale**2 // x.denominator), scale)

    root = sqrt_lo(1 + y)
    exponent = 2 * root / (1 + 2 * y)
    exp_lo = sum(exponent**j / factorial(j) for j in range(21))
    if exp_lo * sqrt_lo(y) <= 1 + root + F(1, scale):
        raise ValueError("Failed to bracket the critical point")
    if 64 * (1 - c)**2 * (1 + y)**3 <= (1 + c)**4 * (1 + 2 * y)**2:
        raise ValueError("Failed the quadratic induction comparison")
    return str(c)


def check():
    polynomial = lower_polynomial()
    z_basis = monomials_on_interval(F(0), F(1, 2))
    coefficients = []
    for strip in range(4):
        b_basis = monomials_on_interval(F(4 * strip, 7), F(4 * (strip + 1), 7))
        for b_row in b_basis:
            in_z = [sum(a * weight for a, weight in zip(column, b_row))
                    for column in zip(*polynomial)]
            for z_row in z_basis:
                coefficients.append(sum(a * weight for a, weight in zip(in_z, z_row)))
    minimum = min(coefficients)
    if minimum <= 0:
        raise ValueError(f"Bernstein certificate did not prove positivity: {minimum}")
    return {"claim_status": "PROVED_UNIVERSAL",
            "domain": "Exact scalar comparisons for the 0.64255 future-mean policy and the stationary 5/8 policy. The IID moment reductions and all-horizon induction are written proofs.",
            "future_mean_ratio_strictly_above": future_mean_bound(),
            "bernstein_coefficients": len(coefficients), "minimum_margin": str(minimum)}


if __name__ == "__main__":
    print(json.dumps(check()))
