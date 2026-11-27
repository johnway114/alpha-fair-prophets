"""Exact certificate for FIVE-GAPS.md. All coordinates below are prize square roots."""
import json
from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
from math import lcm


# Low always spends zero. Each other parameter u gives root spend 2u/(1+u²).
BANDS = tuple((Fraction(0), Fraction(*middle), Fraction(*high)) for middle, high in (
    ((1, 32), (3, 16)), ((3, 29), (16, 21)), ((2, 5), (29, 32)), ((25, 28), (25, 26))))
N = 6  # One sample, then five live draws.
ORDERS = tuple(permutations(range(N)))
COORDS = tuple(combinations_with_replacement(range(N), 2))


def amplitudes(bands):
    residual = Fraction(1)  # square root of remaining budget
    result = []
    for row, band in zip(BANDS, bands, strict=True):
        u = row[band]
        result.append(residual * 2*u/(1+u*u))
        residual *= (1-u*u)/(1+u*u)
    result.append(residual)
    if sum(a*a for a in result) != 1:
        raise ArithmeticError('policy does not exhaust unit budget')
    return result


def patterns(prefix=(0,)):
    if len(prefix) == N:
        yield prefix
    else:
        for left in range(prefix[-1], len(prefix)+1):
            yield from patterns(prefix + (left,))


def rays(top_down=(32,)):
    if len(top_down) == N:
        yield tuple(reversed(top_down))
    else:
        a = top_down[-1]
        for b in ((0, a//2, a) if a else (0,)):
            yield from rays(top_down + (b,))


def in_closure(v, left):
    for j in range(N):
        for i in range(j):
            if i < left[j]:
                if v[j] < 2*v[i]:
                    return False
            elif v[j] > 2*v[i]:
                return False
    return True


def gram(left, integer_amplitudes):
    """Sum of outer products of root allocations in sorted-coordinate order."""
    result = [[0]*N for _ in range(N)]
    for order in ORDERS:
        best = order[0]  # No sample allocation. Higher index means weakly larger value.
        bands = []
        for rank in order[1:-1]:
            bands.append(2 if best < left[rank] else 0 if rank < left[best] else 1)
            best = max(best, rank)
        by_rank = [0]*N
        for rank, a in zip(order[1:], integer_amplitudes[tuple(bands)], strict=True):
            by_rank[rank] = a
        for i, j in COORDS:
            result[i][j] += by_rank[i]*by_rank[j]
    for i, j in COORDS:
        result[j][i] = result[i][j]
    return result


def check():
    actions = {b: amplitudes(b) for b in product(range(3), repeat=4)}
    unit = lcm(*(a.denominator for row in actions.values() for a in row))
    scaled = {b: [a.numerator*(unit//a.denominator) for a in row] for b, row in actions.items()}
    mid = (1,)*4
    dense = sum(actions[mid])**2/5
    # A unique live jackpot sees only middle-band observations before its arrival.
    rare = (actions[mid][-1]**2 + sum(actions[mid[:t]+(2,)+mid[t+1:]][t]**2 for t in range(4)))/5
    candidates = tuple(rays())
    n_cells = n_pairs = 0
    best_num, best_den = 1, 1
    for left in patterns():
        n_cells += 1
        vertices = [v for v in candidates if in_closure(v, left)]
        G = gram(left, scaled)
        for i, v in enumerate(vertices):
            vG = [sum(a*b for a, b in zip(v, col)) for col in G]  # G symmetric
            for w in vertices[i:]:
                n_pairs += 1
                num = sum(a*b for a, b in zip(vG, w))
                # 6! orders times mean live share of the prophet sum (5/6).
                den = 600*unit**2*sum(a*b for a, b in zip(v, w))
                if num*best_den < best_num*den:
                    best_num, best_den = num, den
    certified = Fraction(best_num, best_den)
    if (n_cells, len(candidates), n_pairs) != (132, 63, 6549):
        raise ArithmeticError('incomplete cell/ray enumeration')
    if not (certified == rare and certified > Fraction(627, 1250) and dense > certified):
        raise ArithmeticError(f'unexpected limiting values: {certified=}, {rare=}, {dense=}')
    return {'claim_status': 'PROVED_FINITE_DOMAIN',
            'domain': 'Every mixed ray pair in every closed factor-two root-comparison chamber of sorted six-vectors, averaged over all 720 orders. FIVE-GAPS.md proves coverage of the continuum and the limiting IID upper for this policy.',
            'patterns': n_cells, 'candidate_rays': len(candidates), 'mixed_pairs': n_pairs,
            'orders_per_pattern': len(ORDERS), 'certified_policy_ratio': str(certified),
            'near_constant_limit': str(dense), 'rare_jackpot_limit': str(rare),
            'all_policy_upper_from_one_sample': '77/150'}


if __name__ == '__main__':
    print(json.dumps(check()))
