"""All-share upper and feasible lower certificates for the original IID witness."""
import json
from fractions import Fraction as Q


def direction(numerator):
    r = Q(numerator, 10**12)
    return 2*r/(1+r*r), (1-r*r)/(1+r*r)


def bracket():
    values = (0, 1, 100)  # square roots of values
    probs = (Q(101, 200), Q(49, 99), Q(1, 19800))
    rows = ((0, 0, 414213562373, 995012126778),
            (291983707641, 0, 495380046822, 995012129145),
            (991922828936, 0, 618018952851, 995012496920))
    s = sum(p*t for p,t in zip(probs, values))
    m = sum(p*t*t for p,t in zip(probs, values))
    if (sum(probs), s, m) != (1, Q(1, 2), 1):
        raise ValueError('wrong witness')
    lower = upper = 0
    for h, ph, row in zip(values, probs, rows):
        A, rem = direction(row[0])
        primal = first = later = 0
        for t, pt, code in zip(values, probs, row[1:]):
            B, C = direction(code)
            B, C = rem*B, rem*C
            if min(A, B, C) < 0 or A*A+B*B+C*C != 1:
                raise ValueError('infeasible policy')
            early = h*A+t*B
            primal += pt*(early*early+2*s*C*early+m*C*C)
            ga = h*h+h*(t*B+s*C)/A if h else 0
            gb = t*t+t*(h*A+s*C)/B if t else 0
            gc = m+s*early/C
            first += pt*ga
            later += pt*max(gb, gc)
        lower += ph*primal
        upper += ph*max(first, later)
    lo, hi = Q('0.8354167060949'), Q('0.8354167060952')
    if not lo < lower/(3*m) <= upper/(3*m) < hi:
        raise ValueError('primal/dual certificate failed')
    return {'claim_status':'PROVED_FINITE_DOMAIN', 'domain':'Optimal ex-post ratio, three IID draws of the specified finite law; all real online shares.', 'lower':str(lo), 'upper':str(hi)}


if __name__ == '__main__':
    print(json.dumps(bracket()))
