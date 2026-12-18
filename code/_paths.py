"""Shared paths for all scripts. Scripts can be run from any working directory."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIG = ROOT / "figures"

DATA.mkdir(exist_ok=True)
FIG.mkdir(exist_ok=True)

# Physical constants (SI, CODATA values rounded to the digits used here)
MU0 = 4e-7 * 3.141592653589793          # vacuum permeability, T m / A
KB = 1.380649e-23                        # Boltzmann constant, J / K
QE = 1.602176634e-19                     # elementary charge, C
MUB = 9.2740100783e-24                   # Bohr magneton, J / T
AMU = 1.66053906660e-27                  # atomic mass unit, kg
T_BODY = 310.0                           # K, physiological temperature
