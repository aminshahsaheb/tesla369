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

# ---- M2 lattice (diagnostic only, never a decision value) ------------------------------------------------------------------
LATTICE_STEPS_M = (1.0e-3, 0.5e-3, 0.25e-3)
LATTICE_SHIFTS = "0 or h/3 on each axis (8 shifts)"
LATTICE_EXCEEDS_OPTIMISER_PCT = 0.5            # the lattice maximum may not exceed the multi-start value by more than this
