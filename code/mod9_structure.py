"""Layer A - the arithmetic structure behind "3-6-9".

What this script establishes (mathematical facts, evidence level M):
  * digital root in base b is the residue modulo (b-1);
  * in base 10 the doubling circuit 1->2->4->8->7->5->1 is the orbit of 1 under
    multiplication by 2 in the unit group (Z/9Z)*, which is cyclic of order 6;
  * {0,3,6} is the ideal 3Z/9Z (the non-units); multiplication by a unit that is
    2 mod 3 swaps 3 and 6, multiplication by a unit that is 1 mod 3 fixes them;
  * the "special trio" exists because b-1 = 9 = 3^2. Other bases behave differently.

Outputs: data/base_b_digital_root.csv  (+ printed summary)
"""
import csv
from math import gcd

from _paths import DATA


def digital_root(n: int, base: int = 10) -> int:
    """Iterated digit sum; equals 1 + (n-1) mod (base-1) for n >= 1."""
    if n == 0:
        return 0
    return 1 + (n - 1) % (base - 1)


def digital_root_by_iteration(n: int, base: int = 10) -> int:
    """Literal iterated digit sum, used to cross-check digital_root()."""
    while n >= base:
        s = 0
        while n:
            s += n % base
            n //= base
        n = s
    return n


def units(m: int):
    return [a for a in range(1, m) if gcd(a, m) == 1]


def mult_order(a: int, m: int):
    """Multiplicative order of a modulo m, or None if a is not a unit."""
    if gcd(a, m) != 1:
        return None
    k, x = 1, a % m
    while x != 1 % m:
        x = (x * a) % m
        k += 1
    return k


def orbit(a: int, m: int, start: int = 1):
    seq, x = [], start % m
    while True:
        seq.append(x)
        x = (x * a) % m
        if x == start % m:
            return seq


def base_table(bases=range(3, 31)):
    rows = []
    for b in bases:
        m = b - 1
        u = units(m)
        nonunits = [a for a in range(1, m) if gcd(a, m) != 1]
        o2 = mult_order(2, m)
        rows.append(
            dict(
                base=b,
                modulus=m,
                num_units=len(u),
                num_nonzero_nonunits=len(nonunits),
                nonzero_nonunits=" ".join(map(str, nonunits)),
                order_of_2=o2 if o2 is not None else "",
                doubling_orbit_of_1=len(orbit(2, m)) if o2 is not None else "",
                modulus_is_prime=int(len(u) == m - 1 and m > 1),
            )
        )
    return rows


def main():
    # --- the base-10 facts -------------------------------------------------
    assert all(digital_root(n) == digital_root_by_iteration(n) for n in range(1, 20000))
    cyc = orbit(2, 9)
    print("doubling orbit of 1 mod 9:", cyc)
    print("units of Z/9Z:", units(9))
    print("orders:", {a: mult_order(a, 9) for a in units(9)})
    print("action of units on 3:", {a: (3 * a) % 9 for a in units(9)})
    print("digital roots of 3*2^n:", [digital_root(3 * 2**n) for n in range(12)])
    print("digital roots of 9*2^n:", [digital_root(9 * 2**n) for n in range(12)])

    # fraction of positive integers whose digital root is in {3,6,9}
    N = 9 * 10**4
    frac = sum(digital_root(n) in (3, 6, 9) for n in range(1, N + 1)) / N
    print("fraction with digital root in {3,6,9}:", frac)

    # --- other bases -------------------------------------------------------
    rows = base_table()
    with open(DATA / "base_b_digital_root.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        if r["base"] in (6, 7, 8, 10, 12, 13, 16):
            print({k: r[k] for k in ("base", "modulus", "order_of_2", "nonzero_nonunits")})


if __name__ == "__main__":
    main()
