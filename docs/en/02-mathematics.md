# 02 Mathematics (layer A)

All statements here are mathematical facts or exhaustive computations; they are reproduced by
`code/mod9_structure.py` and checked in `tests/test_core.py`.

## 1. The "doubling circuit" is arithmetic modulo 9

![Doubling circuit](../../figures/fig01_mod9_doubling_circuit.png)

* The digital root of a positive integer in base *b* equals its residue modulo *b-1* (with 0 mapped to *b-1*).
  In base 10 this is arithmetic mod 9, because 10 is congruent to 1 (mod 9).
* Repeated doubling gives 1, 2, 4, 8, 7, 5, 1, ... This is the orbit of 1 under multiplication by 2 in the unit group
  (Z/9Z)* = {1, 2, 4, 5, 7, 8}, which is cyclic of order 6 (2 is a generator; so is 5 = 2 inverse).
* Element orders: ord(1)=1, ord(2)=6, ord(4)=3, ord(5)=6, ord(7)=3, ord(8)=2. Multiplying by 4 or 7 gives a 3-cycle
  (1, 4, 7); multiplying by 8 gives a 2-cycle (1, 8). The choice of "2" is arbitrary.
* {0, 3, 6} is the ideal 3Z/9Z (the non-units). A unit that is 1 mod 3 (1, 4, 7) fixes 3 and 6; a unit that is 2 mod 3
  (2, 5, 8) swaps them. "3 and 6 swap under doubling" is one instance of this rule.
* Every multiple of 9 has digital root 9, so 9 is the zero of the system.

## 2. The "special trio" depends on the base

![Base dependence](../../figures/fig02_base_dependence.png)

A pair or trio of non-unit residues exists only when *b-1* is composite. In base 10, *b-1* = 9 = 3 x 3 gives {3, 6}
(plus 0 = 9). In base 12 the modulus 11 is prime: no non-zero non-units, so there is no special trio. In base 16 the modulus
15 gives {3, 5, 6, 9, 10, 12}. A claim about nature that changes when humans change how they write numbers is a claim about
notation. **Criterion:** a "3-6-9" claim is only physical if it can be restated without reference to base 10.

## 3. Coincidence base rate

A random integer has digital root in {3, 6, 9} with probability 1/3 (the multiples of 3). Large, highly divisible numbers
chosen by humans for calendars and geometry (360, 108, 1080, 25920) are multiples of 9 *because* they are highly
divisible, not because of a cosmic pattern. Finding "3-6-9" in a list of arbitrary constants is therefore close to
guaranteed. A match counts as evidence only if the list and the rule were fixed before looking, and the observed rate is
compared with 1/3.

## 4. The Rodin map: where the design choices are `[P]`

Rodin and Volk (2010, Proceedings of the NPA) describe a 360-cell map folded onto a cylinder and then a torus, with choices
such as rotation and adding or removing columns, and a recommended winding "12 times around the cross-section and
5 around the circumference". By the paper's own conclusion no controlled quantitative study existed and the phenomena
reported were not confirmed by the authors; the paper contains no measurements.

* A step of 5 over 12 positions visits all 12 stations (gcd(5, 12) = 1), but the relevant group is (Z/12Z)* = {1, 5, 7, 11}
  (Klein four-group; 5 has order 2). It has no structural link to the cyclic group of order 6 modulo 9.
* 2^(5/12) = 1.33484 is close to 4/3 (the equal-tempered fourth). The fraction 5/12 counts semitones; it is not a
  frequency ratio.
* The numbers 5 and 12 are therefore design choices (music and calendar associations at best), not consequences of
  mod-9 structure. If (5, 12) or (1, 5) were chosen after the fact, the link to 3-6-9 is removed for the coil geometry.

## 5. What the mathematics settles

| Statement | Verdict |
|---|---|
| the doubling pattern is fully explained by modular arithmetic | proven |
| 3 and 6 are special only because 9 = 3 x 3 in base 10 | proven |
| a physical significance of the pattern | no argument given |
| the coil geometry follows from mod-9 structure | no derivation exists |
