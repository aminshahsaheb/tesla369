"""Field of the geometry files (data/protocol/), including current_sign and winding_weight.

This is the only place where a protocol model is turned into a field: the run reads the files, never a hand-made model (GPT, round 10:
the round-9 scripts computed unweighted single paths and left Ref-1 out).

The segment sum uses a small C kernel (segments_kernel.c) built on demand into code/_build/; without a C compiler it falls back to the
numpy kernel of round4_checks, which is the reference the tests compare against.
"""
import ctypes
import hashlib
import os
import platform
import shutil
import subprocess
from pathlib import Path

import numpy as np

from protocol_geometry import OUT, read_units, validate
from round4_checks import field_chunked, loop_field_broadcast

HERE = Path(__file__).resolve().parent
BUILD = HERE / "_build"
CFLAGS = ["-O3", "-fPIC", "-shared", "-fopenmp", "-fno-fast-math", "-ffp-contract=off"]


def _build_key(cc, source):
    """Names a build after what goes into it: source, compiler (path and version), flags and machine.

    A time stamp cannot see a new flag or a new compiler (GPT, round 11)."""
    version = subprocess.run([cc, "--version"], capture_output=True).stdout
    h = hashlib.sha256()
    for part in (source, os.path.realpath(cc).encode(), version, " ".join(CFLAGS).encode(),
                 f"{platform.system()} {platform.machine()}".encode()):
        h.update(len(part).to_bytes(8, "little"))
        h.update(part)
    return h.hexdigest()[:16]


def _load_kernel():
    """(library or None, description of the build for the run record)."""
    cc = shutil.which("gcc") or shutil.which("cc")
    src = HERE / "segments_kernel.c"
    if cc is None:
        return None, "no compiler"
    key = _build_key(cc, src.read_bytes())
    so = BUILD / f"segments_kernel-{key}.so"
    if not so.exists():
        BUILD.mkdir(exist_ok=True)
        tmp = BUILD / f"{so.name}.{os.getpid()}.tmp"
        r = subprocess.run([cc, *CFLAGS, str(src), "-o", str(tmp), "-lm"], capture_output=True, text=True)
        if r.returncode != 0:
            return None, "build failed"
        os.replace(tmp, so)
    lib = ctypes.CDLL(str(so))
    arr = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
    lib.segments_field.argtypes = [arr, ctypes.c_long, arr, arr, ctypes.c_long, arr]
    lib.segments_field.restype = None
    return lib, f"build {key}, library sha256 {hashlib.sha256(so.read_bytes()).hexdigest()}"


_KERNEL, KERNEL_BUILD = _load_kernel()
KERNEL_NAME = "numpy" if _KERNEL is None else "c"


def segments_sum(P, a, b):
    """Field (T/A) of the segments a->b at points P (Np,3)."""
    if _KERNEL is None:
        return field_chunked(P, a, b, chunk=1000)
    P, a, b = (np.ascontiguousarray(v, dtype=np.float64) for v in (P, a, b))
    out = np.empty_like(P)
    _KERNEL.segments_field(P, len(P), a, b, len(a), out)
    return out


class Model:
    """Sum over the units (paths or rings) of one geometry file, each times current_sign x winding_weight."""

    def __init__(self, name, units):
        self.name = name
        self.kind = units[0]["kind"]
        if self.kind == "paths":
            self.segments = [(u["sign"] * u["weight"], np.ascontiguousarray(u["P"][:-1]), np.ascontiguousarray(u["P"][1:])) for u in units]
        else:
            self.radius = np.array([u["radius"] for u in units])
            self.z = np.array([u["z"] for u in units])
            self.factor = np.array([u["sign"] * u["weight"] for u in units])

    def __call__(self, P):
        P = np.atleast_2d(np.asarray(P, float))
        if self.kind == "paths":
            return sum(f * segments_sum(P, a, b) for f, a, b in self.segments)
        out = np.empty_like(P)
        chunk = max(1, 200_000 // len(self.radius))
        for i in range(0, len(P), chunk):
            Q = P[i:i + chunk]
            rho = np.hypot(Q[:, 0], Q[:, 1])[:, None]
            q, bz = loop_field_broadcast(rho, Q[:, 2][:, None] - self.z[None, :], self.radius[None, :])
            qs = q @ self.factor
            out[i:i + chunk, 0] = qs * Q[:, 0]
            out[i:i + chunk, 1] = qs * Q[:, 1]
            out[i:i + chunk, 2] = bz @ self.factor
        return out


def load_model(name, folder=OUT):
    """The weighted field of data/protocol/<name>_*.csv; refuses a file that does not validate."""
    bad = validate(name, folder)
    if bad:
        raise ValueError(f"geometry {name} is invalid: {bad[:3]}")
    return Model(name, read_units(name, folder))
