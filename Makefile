# Reproduce every number and figure in the dossier.
#   make          -> data, figures, tests
#   make test     -> unit tests only
PY ?= python3

.PHONY: all data figures test clean

all: data figures test

data:
	$(PY) code/mod9_structure.py
	$(PY) code/power_systems.py
	$(PY) code/rsi2013_vs_rmf2024.py
	$(PY) code/round3_checks.py
	$(PY) code/round4_checks.py
	$(PY) code/round5_checks.py
	$(PY) code/round6_checks.py
	$(PY) code/round7_checks.py
	$(PY) code/protocol_geometry.py
	$(PY) code/round8_checks.py
	$(PY) code/round9_checks.py
	$(PY) code/protocol_run.py
	$(PY) code/round10_checks.py
	OMP_NUM_THREADS=1 $(PY) code/round11_checks.py
	OMP_NUM_THREADS=1 $(PY) code/round12_checks.py
	$(PY) code/rodin_biot_savart.py
	$(PY) code/biophysics_estimates.py

figures: data
	$(PY) code/make_figures.py

test:
	$(PY) -m unittest discover -s tests -v

clean:
	rm -rf code/__pycache__ tests/__pycache__
