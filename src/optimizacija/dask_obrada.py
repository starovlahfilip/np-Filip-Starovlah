
import dask
import dask.array as da


def obradi_podatke_dask(
    podaci: da.Array,
) -> dict[str, float]:
    """
    Obrada velikog skupa podataka pomocu Dask-a.
    """
    if podaci.size == 0:
        raise ValueError("Skup podataka ne smije biti prazan.")

    minimum, maksimum, prosjek, varijansa = dask.compute(
        podaci.min(),
        podaci.max(),
        podaci.mean(),
        podaci.var(),
    )

    return {
        "minimum": float(minimum),
        "maksimum": float(maksimum),
        "prosjek": float(prosjek),
        "varijansa": float(varijansa),
    }
