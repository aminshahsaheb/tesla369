"""Single source of the numerical constants named in the protocol draft (doc 09, sections 5 and 10).

Every script that is part of the protocol run imports its seeds, optimiser settings and tolerances from here, so that the written
specification and the code that runs cannot drift apart (GPT, round 9: the second method of M1 was specified with seed 202604 while
the code used its default seed 7). tests/test_core.py::TestRound9 checks that the function defaults are these values.
"""

# ---- seeds (doc 09, section 5) -------------------------------------------------------------------------------------------
SEEDS_MULTISTART = (202601, 202602, 202603)   # repeat seeds of the M2 multi-start rule
SEED_M1_SOBOL = 202604                        # second method of M1: scrambled Sobol sampler on the sphere
SEED_M4_SOBOL = 202605                        # M4: scrambled Sobol sampler in the ball

# ---- M2 multi-start rule -------------------------------------------------------------------------------------------------
N_START = 24                                   # surface starts and interior starts, per seed
POWELL_M2 = dict(xtol=1e-6, ftol=1e-13, maxiter=300)
M2_SPREAD_LIMIT_PCT = 0.5                      # (max - min) / mean over the 3 seeds, separately for surface and interior sets
M2_DELTA = 2e-5                                # central-difference step of the multi-start objective (0.02 mm)

# ---- M1 second method ----------------------------------------------------------------------------------------------------
M1_SOBOL_LOG2 = 13                             # 2^13 points
M1_N_REFINE = 8                                # best points refined by Powell
POWELL_M1 = dict(xtol=1e-7, ftol=1e-12, maxiter=200)
M1_STEPS_ORDER4_M = (4e-5, 2e-5)               # 0.04 and 0.02 mm
M1_AGREE_PCT = 0.5

# ---- M1 first method, final-value rules (round 10: GPT found these hard-coded in the scripts) ------------------------------
M1_FIB_POINTS = 20000
M1_STEPS_PRIMARY_M = (2e-5, 1e-5, 5e-6)        # 0.02, 0.01, 0.005 mm, second order
M1_CONVERGED_PCT = 1.0                         # last two steps of either method
M1_INTERIOR_LIMIT_PCT = 0.05                   # interior lattice may not exceed the surface value by more than this
M1_INTERIOR_LATTICE_M = (1.0e-3, 0.5e-3)       # NOT fixed in draft v2.5; chosen at round 10 and stated as such

# ---- M2 final value --------------------------------------------------------------------------------------------------------
M2_STEPS_M = (2e-5, 1e-5, 5e-6)                # the multi-start rule is run at each
M2_CONVERGED_PCT = 1.0                         # last two steps
M2_SURFACE_POINTS = 20000                      # sphere-surface sampling (diagnostic); count NOT fixed in draft v2.5

# ---- M4 --------------------------------------------------------------------------------------------------------------------
M4_GL_ORDERS = (6, 10, 14, 18)
M4_SOBOL_LOG2 = (12, 14, 16)
M4_LIMIT_PCT = 0.5                             # last two orders of each quadrature, and between the two

# ---- knot polyline convergence ---------------------------------------------------------------------------------------------
KNOT_SEGMENTS_CHECK = (1200, 2400, 4800)
KNOT_LIMIT_PCT = 0.5

# ---- decision rule (doc 09, section 6) --------------------------------------------------------------------------------------
MODELS = ("rodin_a", "rodin_b")
VALID_REFERENCES = ("ref1", "ref2", "ref3")
SENSITIVITY_REFERENCE = "ref4b"                # second reading required by section 6; never carries the verdict
BESIDE_ONLY = ("ref4",)                        # reported, not in the rule
GRADIENT_MARGIN = 1.10                         # M1 and M2 against the best valid reference
M3_FLOOR = 0.90                                # M3 against the best valid reference

# ---- M2 lattice (diagnostic only, never a decision value) ------------------------------------------------------------------
LATTICE_STEPS_M = (1.0e-3, 0.5e-3, 0.25e-3)
LATTICE_SHIFT_FRACTIONS = (0.0, 1.0 / 3.0)    # of h, on each axis: 8 shifts
LATTICE_DELTA_M = 2e-5                        # difference step used on the lattice nodes
LATTICE_EXCEEDS_OPTIMISER_PCT = 0.5            # the lattice maximum may not exceed the multi-start value by more than this
