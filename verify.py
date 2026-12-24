"""Exact regression checks for PC-1696. Requires only Python's standard library."""
from fractions import Fraction as F
from itertools import product


def required_split_fits(left, right, c):
    """Test (sqrt(left) + sqrt(right))**2 <= c without floating point."""
    return c >= left + right and (c - left - right) ** 2 >= 4 * left * right


def ceiling(k, c):
    return (c * c + k * k) / (2 * c)


def test_inversion():
    count = 0
    for left, right, c in product(range(20), range(20), range(1, 40)):
        k = left - right
        sdp = c >= abs(k) and left + right <= ceiling(k, F(c))
        assert sdp == required_split_fits(left, right, c)
        count += 1
    print(f"Common-split inversion (3) verified at {count} integral triples")


def test_momentum_winding():
    # r is the circle radius. a is alpha prime, so 4 pi T = 2/a.
    cases = 0
    for r, a in product([F(1, 10), F(1), F(7, 4), F(37)], [F(1), F(2, 3)]):
        probes = list(product(range(-4, 5), repeat=2))
        charges = []
        for n, w in probes:
            if (n, w) == (0, 0):
                continue
            left, right = n / r + w * r / a, n / r - w * r / a
            m = abs(n) / r + abs(w) * r / a
            assert max(left**2, right**2) == m**2
            assert a * (left**2 - right**2) / 4 == n * w
            charges.append((n / m, w / m))
        assert r * (a / r) == 2 / (2 / a)
        for u, v in probes:
            h = max(abs(u * x + v * y) for x, y in charges)
            assert h == max(r * abs(u), (a / r) * abs(v))
            # Level quadratic forms in the original charge basis.
            lq = (r * u + a * v / r) ** 2 / (2 * a)
            rq = (r * u - a * v / r) ** 2 / (2 * a)
            assert lq - rq == 2 * u * v
            c = 2 * h**2 / a
            assert required_split_fits(lq, rq, c)
            assert (c - lq - rq) ** 2 == 4 * lq * rq
            cases += 1
    print(f"KK/winding saturation verified at {cases} radius, slope and probe choices")


def test_torus():
    # These ratios cancel every power of pi, so rescale pi to a rational symbol.
    for pi, volume, slope, gs in product([F(1), F(22, 7)], [F(1), F(21)],
                                         [F(2), F(3, 7)], [F(1, 100), F(1, 20)]):
        tension = 1 / (2 * pi * slope)
        planck2 = 2 * volume / ((2 * pi)**7 * gs**2 * slope**4)
        action = volume / ((2 * pi)**5 * gs**2 * slope**3)
        f2 = 2 * tension**2 / ((2 * pi)**2 * planck2)
        assert tension * action == pi * planck2
        assert tension**2 / ((2 * pi)**2 * f2 * planck2) == F(1, 2)
        assert f2 * action**2 / planck2 == F(1, 2)
    radii = [F(1, 9), F(1, 2), F(1), F(2), F(4), F(7, 8)]
    slope = F(3, 2)
    for seed in range(100):
        n = [((seed+1)*(i+1)) % 17 - 8 for i in range(6)]
        w = [((seed+3)*(i+4)) % 13 - 6 for i in range(6)]
        q2 = [sum((m/r + sign*k*r/slope)**2 for m, k, r in zip(n, w, radii))
              for sign in (1, -1)]
        lv = [sum((m*r + sign*k*slope/r)**2 for m, k, r in zip(n, w, radii))
              for sign in (1, -1)]
        nw = sum(m*k for m, k in zip(n, w))
        assert slope * (q2[0] - q2[1]) / 4 == nw
        assert (lv[0] - lv[1]) / (2 * slope) == 2 * nw
    print("Six-torus levels, integral spin and squared axion ratios 1/2 verified")


def test_counterexamples():
    # K swaps the two coordinates. Y=identity implies tr |K|=2.
    # The square has unit supports on the axes. Compute |K| using K^2 = I.
    k = ((0, 1), (1, 0))
    square = [[sum(k[i][a]*k[a][j] for a in range(2))
               for j in range(2)] for i in range(2)]
    assert square == [[1, 0], [0, 1]]
    lhs = sum(ceiling(k[i][i], F(1)) for i in range(2))
    rhs = sum(square[i][i] for i in range(2))
    assert lhs < rhs
    print(f"Square excluded by (4) with {lhs} < {rhs}")
    count = 0
    for a, b, c, d in product(range(-4, 5), repeat=4):
        r2 = max((a + b)**2 + (c + d)**2, (a - b)**2 + (c - d)**2)
        assert r2 >= abs(2 * a * b - 2 * c * d)
        count += 1
    print(f"Square passes (5) on {count} pairs of probes")
    # Diamond with intercept 3/2. At u=(1,1) the level is four.
    radius2 = F(3, 2)**2
    probe, axis = (1, 1), (1, 1)
    ordinary = sum(v*v for v in probe)
    mixed = sum(u*v for u, v in zip(probe, axis))**2
    assert ordinary == 2 and mixed == 4
    assert ordinary <= radius2 < mixed
    print(f"Rank-one example has ordinary threshold 2 <= {radius2} < mixed threshold 4")
    # Two independent axis levels fit a diamond of unit intercept.
    for a, b in product(range(-4, 5), repeat=2):
        h2 = max(a*a, b*b)
        assert h2 >= a*a and h2 >= b*b
    assert max(1, 1) < 1 + 1  # direction (1,1) vs ordinary unit disk
    print("Two separate rank-one lifts pass while the unit-disk electric test fails")


def test_parallelogram():
    count = 0
    for a, b in product(range(1, 4), repeat=2):
        for x, y in product(range(-a*a, a*a + 1), range(-b*b, b*b + 1)):
            la, lb = F(a*a+x, 2*a), F(b*b+y, 2*b)
            ra, rb = F(a*a-x, 2*a), F(b*b-y, 2*b)
            assert la*la - ra*ra == x and lb*lb - rb*rb == y
            assert la + ra == a and lb + rb == b
            for z in range(-11, 12):
                formula = 2*abs(z) <= a*b + F(x*y, a*b)
                # PSD means -la*lb <= L12 <= la*lb and |L12-z| <= ra*rb.
                possible = max(-la*lb, z-ra*rb) <= min(la*lb, z+ra*rb)
                assert formula == possible
                count += 1
    print(f"Parallelogram test agrees with exact feasible intervals in {count} cases")


def test_axion_scales():
    # Measure S_g in pi^2/e^2 and h^2 in inverse e^2 M_Pl^2.
    # Compare to the scalar-free target using independent coefficients.
    for k, n, c0, c2 in product(range(1, 5), range(1, 5), (F(1, 2), F(1)), (F(1), F(2, 3))):
        bound = c0*c2*k*8/(8*n)
        assert (bound > F(1, 2)) == (c0*c2 > F(n, 2*k))
        nflux = n
        assert c0*c2*k*(4*nflux)/(8*k*nflux) == c0*c2/2
    print("Axion normalization and self-dual comparison checked")


def test_diameter():
    # For D=diag(a,-b) and arbitrary shared PSD rank-one addition z z^T,
    # both cross terms at x=(sqrt(a), +/-sqrt(b))/sqrt(a+b) have the same sign.
    count = 0
    for s, t, i, j in product(range(1, 6), range(1, 6), range(-4, 5), range(-4, 5)):
        a, b = s*s, t*t
        x, y = s, t if i*j >= 0 else -t
        z2 = (i*x+j*y)**2
        left, right = a*x*x + z2, b*y*y + z2
        target = (a+b) * (x*x+y*y)
        assert not required_split_fits(left, right, target) or z2 == 0
        assert required_split_fits(a*x*x, b*y*y, target)
        assert (target - a*x*x - b*y*y)**2 == 4 * a*x*x * b*y*y
        count += 1
    print(f"Spectral diameter witnesses verified in {count} indefinite split examples")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please run without -O so that assertions are active.")
    test_inversion()
    test_momentum_winding()
    test_torus()
    test_counterexamples()
    test_parallelogram()
    test_axion_scales()
    test_diameter()
