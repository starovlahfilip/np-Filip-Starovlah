
import numpy as np


def obradi_podatke_numpy(podaci: np.ndarray) -> dict[str, float]:
    """
    Optimizovana obrada podataka koristeci NumPy.
    """
    if podaci.size == 0:
        raise ValueError("Skup podataka ne smije biti prazan.")

    return {
        "minimum": float(np.min(podaci)),
        "maksimum": float(np.max(podaci)),
        "prosjek": float(np.mean(podaci)),
        "varijansa": float(np.var(podaci)),
    }
