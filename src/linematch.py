"""Lossless, single-mode line with positive real characteristic impedance."""
from cmath import exp
from dataclasses import dataclass
from math import inf, isfinite, log10, pi

C = 299_792_458  # exact speed of light in vacuum, m/s
EPS = 1e-12


@dataclass(frozen=True)
class Match:
    gamma_load: complex
    gamma_input: complex
    normalized_load: complex | None
    input_ohm: complex | None
    vswr: float
    return_loss_db: float
    mismatch_loss_db: float
    source_transfer: float


def analyze(load_ohm: complex | None, *, z0_ohm: float = 50, source_ohm: complex = 50,
            frequency_hz: float = 0, length_m: float = 0, velocity_factor: float = 0.66) -> Match:
    """Use None for open impedance, both at load and at the input reference plane."""
    scalars = (z0_ohm, frequency_hz, length_m, velocity_factor)
    if not all(map(isfinite, scalars)) or z0_ohm <= 0 or frequency_hz < 0 or length_m < 0:
        raise ValueError("Expected positive real Z0 and finite nonnegative frequency and length")
    if not 0 < velocity_factor <= 1:
        raise ValueError("Velocity factor must be in (0, 1]")
    source = complex(source_ohm)
    if source.real <= 0 or not all(map(isfinite, (source.real, source.imag))):
        raise ValueError("Source impedance must be finite with positive real part")
    if load_ohm is None:
        gamma = 1 + 0j
        normalized = None
    else:
        load = complex(load_ohm)
        if load.real < 0 or not all(map(isfinite, (load.real, load.imag))):
            raise ValueError("Load must be finite and passive or represented as open")
        normalized = load / z0_ohm
        gamma = (load - z0_ohm) / (load + z0_ohm)
    turns = frequency_hz * length_m / (C * velocity_factor)
    if not isfinite(turns):
        raise ValueError("Electrical length is too large")
    gamma_in = gamma * exp(-4j * pi * (turns % 0.5))
    impedance = (z0_ohm * (1 + gamma_in) / (1 - gamma_in)
                 if abs(1 - gamma_in) >= EPS else None)
    magnitude = min(1.0, abs(gamma))
    admitted = (1 - magnitude) * (1 + magnitude)
    gamma_source = (source - z0_ohm) / (source + z0_ohm)
    efficiency = (1 - abs(gamma_source)**2) * admitted / abs(1 - gamma_source * gamma_in)**2
    return Match(gamma, gamma_in, normalized, impedance,
                 (1 + magnitude) / (1 - magnitude) if magnitude < 1 else inf,
                 -20 * log10(magnitude) if magnitude else inf,
                 -10 * log10(admitted) if admitted else inf,
                 max(0.0, min(1.0, efficiency)))
