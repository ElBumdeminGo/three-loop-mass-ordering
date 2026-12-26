"""Exact checks for the three-loop mass-ordering note. Python 3.9+, standard library.

No solver, network or floating-point decisions. Run with no arguments.
Optionally pass the two original Zenodo PDFs, Walk-Through then Narrative.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys


def check(condition, label):
    if not condition:
        raise AssertionError(label)


def det(M):
    """Laplace expansion, independent of the simplified cubic in the note."""
    (a, b, c), (d, e, f), (g, h, i) = M
    return a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)


def shifted(t, edges):
    """t I - C, with edges in order 12, 13, 23."""
    x, y, z = edges
    return ((t, -x, -y), (-x, t, -z), (-y, -z, t))


def form(M, v):
    return sum(v[i]*M[i][j]*v[j] for i in range(3) for j in range(3))


def fmt(x):
    with localcontext() as ctx:
        ctx.prec = 32
        return f"{Decimal(x.numerator) / Decimal(x.denominator):+.12f}"


def level_interval(edges):
    """Bound 3 - rho(C). Strictly positive edges give exactly one positive root."""
    lo, hi = F(0), F(3)
    p = lambda r: det(shifted(r, edges))
    check(min(edges) > 0 and p(lo) < 0 < p(hi), "positive bound level")
    for _ in range(96):
        mid = (lo + hi) / 2
        if p(mid) < 0:
            lo = mid
        else:
            hi = mid
    check(p(lo) < 0 <= p(hi) and hi-lo < F(1, 10**27), "root enclosure")
    return 3-hi, 3-lo


def rotation_case(d, h, sign):
    """Check the matrix and its quadratic-form certificate in rational arithmetic."""
    edges = (F(1), d+h, d-h)
    check(sum(edges) == 1+2*d < 3, "coupling sum")
    check(0 <= h < d < 1, "strictly positive weights")
    check(1-d*d <= F(1, 400) and h*h <= 6*(1-d*d), "linked-ring range")
    # Unit normals from the paper. Squared components of the third normal.
    squares = (h*h/6, d*d/10, 1 - h*h/6 - d*d/10)
    check(min(squares) >= 0 and sum(squares) == 1, "unit vector")
    check(F(3, 8)*squares[0] == (h/4)**2, "x contribution to dot product")
    check(F(5, 8)*squares[1] == (d/4)**2, "y contribution to dot product")
    gram = shifted(1, tuple(-e/4 for e in edges))
    check(1-gram[0][1]**2 > 0 and det(gram) > 0, "positive Gram matrix")
    M = shifted(2, edges)
    residual = 3*(1-d*d) - h*h
    check(det(M) == 2*residual and sign*residual > 0, "determinant")
    v = (d+h/3, d-h/3, F(1))
    check(form(M, v) == 2*residual/3, "square completion")
    # Equality of quadratic forms on e_i and e_i + e_j fixes all six coefficients.
    for u, v, w in ((1,0,0), (0,1,0), (0,0,1), (1,1,0), (1,0,1), (0,1,1)):
        rhs = (u+v-2*d*w)**2/2 + 3*(u-v-2*h*w/3)**2/2 + 2*residual*w*w/3
        check(form(M, (u, v, w)) == rhs, "quadratic-form identity")
    low, high = level_interval(edges)
    check(0 < low <= high < 3, "binding")
    check(min(sign*(low-1), sign*(high-1)) > 0, "ordering")
    return det(M), low-1, high-1


def linking_bounds():
    """Uniform bounds for Section 5, for all |sin(theta)| <= 1/20, cos(theta)>0."""
    # For pairs 13 and 23, the absolute z component of the cross product
    # is at least sqrt(3/80) d - sqrt(5/8) h / sqrt(6).
    # Bound these two terms separately by comparing their squares.
    check(F(3, 80)*F(399, 400) > F(19, 100)**2, "positive contribution")
    check(F(5, 8)*F(1, 400) < F(1, 25)**2, "opposing contribution")
    check(F(19, 100)-F(1, 25) > F(1, 8), "cross-product lower bound")
    check(4*F(3, 8)*F(5, 8) > F(1, 8)**2, "pair 12")
    # Each dot product is at most (1+sqrt(6)/20)/4 < 1/2.
    check(F(6, 400) < 1, "plane angle")
    # In radius units, center distances are 1/100 or 2/100.
    for a in (F(1, 100), F(1, 50)):
        loss = 4*a*a/3
        check(loss < a/8 and 2*(1-loss) > a, "interleaved chord endpoints")


def constrained_examples():
    """Section 8. Compare configurations on two smooth parameter families."""
    for j in (1, 2):
        for k in range(4, 17):
            t = F(1, 2**k)
            h = t**j
            sigma = -h*h/4
            d = 1+sigma/2
            weaker = (F(1), d, d)
            redistributed = (F(1), d+h, d-h)
            check(sum(weaker) == sum(redistributed) == 3+sigma, "same reduced total")
            check(3*(1-d*d)-h*h == -h*h/4 - 3*h**4/64, "constrained residual")
            rotation_case(d, F(0), 1)
            rotation_case(d, h, -1)
    print("PASS  26 constrained pairs, spanning both Jacobian ranks.")


def matched_spread():
    """Same mean AND spread, different sign. The product of deviations decides."""
    t = F(1, 66)
    m = (1-6*t*t)/(1-3*t*t)
    s = (m+2)*t
    check(3*m*m + m**3 + (6-3*m)*s*s == 4, "central value")
    for a in (s, -s):
        edges = (m+2*a, m-a, m-a)
        check(sum(edges) == 3*m < 3, "common sum")
        check(sum((x-m)**2 for x in edges) == 6*s*s, "common spread")
        check(det(shifted(2, edges)) == -4*a**3, "opposite determinants")
        low, high = level_interval(edges)
        check(max(a*(low-1), a*(high-1)) < 0, "opposite signs")
        print(f"  s direction {int(a/s):+d}  shift {fmt((low+high)/2-1)}")


def main():
    linking_bounds()
    ref = (F(1),)*3
    check(det(shifted(2, ref)) == 0, "symmetric reference")
    check(det(shifted(-1, ref)) == 0, "symmetric upper levels")
    d, h = F(1943, 1945), F(216, 1945)
    check(h*h == 6*(1-d*d), "rotation")
    first = 4*(1-d)/3
    check(first == F(8, 5835), "linear estimate")
    print(f"Reference level 1. Both linear estimates {first} = {fmt(first)}")
    for label, offset, sign, integer in (("A", 0, 1, 1370958452),
                                        ("B", h, -1, -1372210322)):
        D, low, high = rotation_case(d, F(offset), sign)
        check(D == sign*F(46656, 3783025), "exact determinant value")
        check(F(integer, 10**12) < low <= high < F(integer+1, 10**12),
              "published enclosure")
        print(f"{label}  det(2I-C) = {D}  shift {fmt((low+high)/2)}")
    constrained_examples()
    print("Same sum and spread")
    matched_spread()
    # Rational parametrization of h^2 = 6(1-d^2), approaching symmetry.
    for exp in range(10):
        t = F(1, 108 * 2**exp)
        c = (1-6*t*t)/(1+6*t*t)
        q = 12*t/(1+6*t*t)
        check(q*q == 6*(1-c*c), "rational rotation")
        rotation_case(c, F(0), 1)
        rotation_case(c, q, -1)
    print("PASS  Exact rational checks, including 10 pairs approaching symmetry.")


if __name__ == "__main__":
    if len(sys.argv) not in (1, 3):
        raise SystemExit("Usage: python verify.py [Walk-Through.pdf Narrative.pdf]")
    if len(sys.argv) == 3:
        hashes = ("f19cfd60c3d2382b4a11c4a731f978009e602f8de9a7a06a07160cc147df23be",
                  "07e05888183d3b1985b23ae415be6069ddb9860f27bb2c9910b69a4616651e1c")
        for path, expected in zip(sys.argv[1:], hashes):
            check(sha256(Path(path).read_bytes()).hexdigest() == expected, path)
        print("PASS  Two archived PDF hashes match.")
    main()
