"""Finite arithmetic in ONE-SAMPLE.md; the general Ramsey and moment proofs are written."""
import json
from fractions import Fraction as F
from itertools import permutations
from math import factorial


# Each triple is (root spend numerator, root retention numerator, denominator).
RULES = {
    3: (((12, 5, 13), (40, 399, 401)), ((99, 20, 101), (20, 99, 101))),
    4: (((3, 4, 5), (40, 399, 401)), ((99, 20, 101), (40, 399, 401)),
        ((99, 20, 101), (40, 399, 401))),
    5: (((900, 2419, 2581), (48, 575, 577)), ((247, 96, 265), (19, 180, 181)),
        ((195, 28, 197), (108, 725, 733)), ((675, 52, 677), (16, 63, 65))),
}


def nested_tail_guarantee(n, decisions):
    N = n + 1
    totals = [F(0) for _ in range(N)]
    for order in permutations(range(N)):
        best = order[0]  # Sample is observed, never allocated to; rank zero is best.
        remaining = F(1)  # Square root of residual budget.
        by_rank = [F(0) for _ in range(N)]
        for rank, (record, other) in zip(order[1:-1], decisions, strict=True):
            spend, retain, den = record if rank < best else other
            if spend**2 + retain**2 != den**2:
                raise ValueError('infeasible root amplitudes')
            by_rank[rank] = remaining * F(spend, den)
            remaining *= F(retain, den)
            best = min(best, rank)
        by_rank[order[-1]] = remaining
        h = F(0)
        for i, amplitude in enumerate(by_rank):
            h += amplitude
            totals[i] += h*h
    return min(total*N/(factorial(N)*n*j) for j, total in enumerate(totals, 1))


def secretary_ceiling(n, k):
    N = n + k
    # Rank-history dynamic program; independently compare to the threshold sum.
    v = F(0)
    for j in range(N, k, -1):
        v += max(F(0), F(j, N) - v) / j
    bound = v*N/n
    if k:
        formula = max(F(r, n)*sum(F(1, j) for j in range(r, N)) for r in range(k, N))
        if formula != bound:
            raise ArithmeticError('threshold and rank-recursion values disagree')
    return bound


def five_date_rank_ceiling():
    # Unconditional sums over all permutations sharing a given record-flag prefix.
    # This incorporates the conditional expectation of the future Cauchy weights.
    stop = {}
    w = F(23, 25)
    for order in permutations(range(6)):
        flags = tuple(order[t] > max(order[:t]) for t in range(1, 6))
        special = next((i for i in (1, 2, 3) if flags[i]), 4)
        gamma = [8 if i == special else (2 if i == 0 else 3) if record else 1
                 for i, record in enumerate(flags)]
        total = sum(gamma)
        for i, record in enumerate(flags):
            prefix = flags[:i+1]
            price = w*(i+2)*int(record) + (1-w)*F(total, gamma[i])
            stop[prefix] = stop.get(prefix, F(0)) + price/5

    def optimum(prefix):
        now = stop.get(prefix, F(0))
        if len(prefix) == 5:
            return now
        return max(now, optimum(prefix + (False,)) + optimum(prefix + (True,)))

    result = optimum(()) / factorial(6)
    if result != F(623, 1250):
        raise ArithmeticError(f'five-date rank obstruction mismatch: {result}')
    return str(result)


def check():
    # d>0, and 1/4-d^2 = d^2/4 balances the two gains. Also certify decimal rounding.
    d_squared = F(1, 5)
    if F(1, 4) - d_squared != d_squared/4 or d_squared <= (2*F(7236, 10000)-1)**2:
        raise ArithmeticError('two-date comparison constant failed')
    lower = {n: nested_tail_guarantee(n, rule) for n, rule in RULES.items()}
    if lower[3] <= F(585, 1000) or lower[4] <= F(518, 1000) or lower[5] <= F(4856, 10000):
        raise ArithmeticError(f'insufficient finite policy guarantee: {lower}')
    caps = {n: secretary_ceiling(n, 1) for n in range(2, 8)}
    if secretary_ceiling(2, 0) != F(1, 2) or caps[6] != F(29, 60) or caps[7] >= F(1, 2):
        raise ArithmeticError('horizon boundary comparison failed')
    return {'claim_status': 'PROVED_FINITE_DOMAIN',
            'domain': 'Exact scalar check for two live dates; all permutations for the three-to-five-date attainable bounds and five-date rank-only upper; secretary constants n=2..7. The law-uniform reductions and asymptotics are written proofs.',
            'rank_only_ceiling_n5': five_date_rank_ceiling(),
            'two_date_lower': '(1+1/sqrt(5))/2',
            'attainable_rank_policy_lower': {n: str(x) for n, x in lower.items()},
            'one_sample_ceilings': {n: str(x) for n, x in caps.items()}}


if __name__ == '__main__':
    print(json.dumps(check()))
