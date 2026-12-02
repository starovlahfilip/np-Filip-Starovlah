
import timeit

import dask.array as da
import numpy as np

from src.optimizacija.dask_obrada import obradi_podatke_dask
from src.optimizacija.optimizovana import obradi_podatke_numpy


def main() -> None:
    generator = np.random.default_rng(42)

    broj_elemenata = 10_000_000
    podaci = generator.uniform(
        1,
        1000,
        size=broj_elemenata,
    ).tolist()

    numpy_podaci = np.array(podaci, dtype=np.float64)

    dask_podaci = da.from_array(
        numpy_podaci,
        chunks=1_000_000,
    )

    # NumPy mjerenje
    vrijeme_numpy = timeit.timeit(
        lambda: obradi_podatke_numpy(numpy_podaci),
        number=3,
    ) / 3

    # Dask mjerenje
    vrijeme_dask = timeit.timeit(
        lambda: obradi_podatke_dask(dask_podaci),
        number=3,
    ) / 3

    rezultat_numpy = obradi_podatke_numpy(numpy_podaci)
    rezultat_dask = obradi_podatke_dask(dask_podaci)

    ubrzanje = vrijeme_numpy / vrijeme_dask

    print("SKALIRANJE POMOCU DASK-A")
    print("-" * 45)
    print(f"Broj elemenata: {broj_elemenata:,}")
    print(f"Broj particija: {dask_podaci.npartitions}")
    print(f"NumPy vrijeme: {vrijeme_numpy:.6f} sekundi")
    print(f"Dask vrijeme: {vrijeme_dask:.6f} sekundi")
    print(f"Odnos NumPy/Dask: {ubrzanje:.2f}x")

    print("\nProvjera rezultata:")
    for kljuc in rezultat_numpy:
        razlika = abs(rezultat_numpy[kljuc] - rezultat_dask[kljuc])
        print(f"{kljuc}: razlika = {razlika:.12f}")


if __name__ == "__main__":
    main()
