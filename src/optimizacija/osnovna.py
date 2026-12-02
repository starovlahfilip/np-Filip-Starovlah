
def obradi_podatke(podaci: list[float]) -> dict[str, float]:
    """
    Racuna osnovne statisticke pokazatelje skupa podataka.
    """
    if not podaci:
        raise ValueError("Skup podataka ne smije biti prazan.")

    ukupno = 0.0
    minimum = podaci[0]
    maksimum = podaci[0]

    for broj in podaci:
        ukupno += broj

        if broj < minimum:
            minimum = broj

        if broj > maksimum:
            maksimum = broj

    prosjek = ukupno / len(podaci)

    suma_kvadrata = 0.0

    for broj in podaci:
        suma_kvadrata += (broj - prosjek) ** 2

    varijansa = suma_kvadrata / len(podaci)

    return {
        "minimum": minimum,
        "maksimum": maksimum,
        "prosjek": prosjek,
        "varijansa": varijansa,
    }
