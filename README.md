# Napredno programiranje — Filip Starovlah

Ovaj GitHub repozitorijum koristi se za sve mini projekte i zadatke iz predmeta Napredno programiranje.

## Radno okruženje

- Python 3.12 ili noviji
- Visual Studio Code
- Ruff — provjera kvaliteta i formatiranje Python koda
- pytest — automatsko testiranje

## Instalacija

Kloniraj repozitorijum i uđi u njegov direktorijum:

```bash
git clone https://github.com/starovlahfilip/np-Filip-Starovlah.git
cd np-Filip-Starovlah
```

Kreiraj i aktiviraj virtuelno okruženje.

Windows:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

Instaliraj razvojne alate:

```bash
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

---

## Zadatak 1: Prosječna cijena

Implementirana je funkcija `prosjecna_cijena(cijene)` u fajlu `src/cijene.py`.

Funkcija računa aritmetičku sredinu proslijeđenih cijena.

Pravila:

- Ulaz mora sadržati najmanje jednu cijenu.
- Cijene moraju biti brojevi (`int` ili `float`).
- Negativne cijene nijesu dozvoljene.
- Za prazan skup podiže se `ValueError`.
- Za vrijednosti koje nijesu brojevi podiže se `TypeError`.

Primjer:

```python
from src.cijene import prosjecna_cijena

print(prosjecna_cijena([10, 20, 30]))  # 20.0
```

### AI asistent — upit i uočeni nedostaci

**Upotrijebljeni upit:**

> Napiši Python funkciju `prosjecna_cijena` koja prima kolekciju cijena i vraća njihovu aritmetičku sredinu. Obradi slučaj prazne kolekcije i neispravnih ulaznih podataka. Napiši pytest testove za normalan slučaj, jednu vrijednost, praznu kolekciju, negativnu cijenu i vrijednost pogrešnog tipa. Koristi čitljiv i jednostavan Python kod.

**Uočeni nedostaci i ograničenja generisanog koda:**

- AI ne zna poslovna pravila zadatka ako nijesu precizno navedena. U ovom primjeru pretpostavljeno je da negativne cijene nijesu dozvoljene.
- Nije definisano zaokruživanje rezultata na određeni broj decimala; funkcija vraća standardni Python rezultat dijeljenja.
- Za novčane iznose `float` može dovesti do sitnih grešaka preciznosti. U stvarnoj finansijskoj aplikaciji bolje je razmotriti `decimal.Decimal`.
- Generisani kod i testove treba pregledati i pokrenuti prije predaje.

---

## Zadatak 2: Refaktorisanje sistema hotelskih rezervacija

Cilj zadatka je refaktorisanje početnog monolitnog Python programa za obradu hotelskih rezervacija, uz primjenu principa čistog dizajna.

Program omogućava:

- Učitavanje hotelskih rezervacija.
- Obračun ukupnog prihoda.
- Izračunavanje ukupnog broja noćenja.
- Izračunavanje prosječne vrijednosti rezervacije.
- Identifikovanje skupih rezervacija.

### Primijenjeni principi

**Single Responsibility Principle (SRP)**

Odgovornosti su razdvojene između nekoliko klasa:

- `Rezervacija` – predstavlja podatke o rezervaciji i računa njenu ukupnu cijenu.
- `ListaRezervacija` – učitava rezervacije.
- `KonzolniIzvjestaj` – prikazuje rezultate obrade.
- `ServisRezervacija` – obrađuje rezervacije i računa statističke podatke.

**Dependency Inversion Principle (DIP)**

Za primjenu DIP principa korišćen je Python `Protocol`.

Definisana su dva protokola:

- `IzvorRezervacija` – definiše ugovor za učitavanje rezervacija.
- `Izvjestaj` – definiše ugovor za prikazivanje rezultata.

Servis rezervacija zavisi od definisanih protokola, a ne od konkretnih implementacija. Na taj način moguće je zamijeniti izvor podataka ili način prikazivanja rezultata bez izmjene glavne logike obrade.

### Testiranje

Za automatsko testiranje korišćen je `pytest`.

Implementirana su tri testa:

1. Provjera ukupnog prihoda i broja noćenja.
2. Provjera prepoznavanja skupih rezervacija.
3. Provjera obrade prazne liste rezervacija.

Za testiranje su korišćene klase `FakeIzvor` i `FakeIzvjestaj`, koje simuliraju izvor podataka i prikaz rezultata.

**Rezultat testiranja:**

- 3 uspješna testa za hotelske rezervacije.
- 5 uspješnih testova za prethodni zadatak prosječne cijene.
- Ukupno 8 uspješnih testova.

### AI asistent — upotrijebljeni promptovi i uočeni nedostaci

**Primjeri upotrijebljenih promptova:**

> Kako refaktorisati monolitni Python program za obradu hotelskih rezervacija primjenom SRP principa?

> Kako koristiti Python Protocol za primjenu Dependency Inversion Principle?

> Kako organizovati projekat u zasebne module i klase?

> Napiši pytest testove koristeći fake izvor podataka.

> Objasni grešku koja nastaje prilikom korišćenja relativnih importa u Python paketima.

**Uočeni nedostaci i korekcije generisanog koda:**

- Prilagođena je struktura projekta kako bi se izbjegao konflikt između fajla i paketa sa istim nazivom.
- Ispravljen je način pokretanja programa korišćenjem Python module režima.
- Nakon promjene naziva projektnog foldera, bilo je potrebno ponovo instalirati pytest u virtuelnom okruženju zbog zastarjele putanje izvršnog fajla.
- Rezultati obračuna provjereni su poređenjem sa početnim monolitnim programom.
- Generisani kod i testovi provjereni su praktičnim izvršavanjem.

AI alat korišćen je kao pomoć u istraživanju, razumijevanju principa dizajna i otklanjanju grešaka. Generisani kod je pregledan, prilagođen i testiran tokom izrade projekta.

---

## Pokretanje testova

Za pokretanje svih testova iz glavnog direktorijuma projekta:

```bash
pytest -v
```

## Ruff — provjera i formatiranje

Provjera kvaliteta koda:

```bash
ruff check .
```

Automatsko formatiranje:

```bash
ruff format .
```

## Struktura projekta

```text
np-filip-starovlah/
├── src/
│   ├── __init__.py
│   ├── cijene.py
│   ├── rezervacije_monolitno.py
│   └── rezervacije/
│       ├── __init__.py
│       ├── models.py
│       ├── protocols.py
│       ├── data_source.py
│       ├── reporter.py
│       ├── reservation_service.py
│       └── rezervacije.py
├── tests/
│   ├── test_cijene.py
│   └── test_rezervacije.py
├── .gitignore
├── pyproject.toml
└── README.md
```


---

## Mini projekat 2: mini okvir za ML eksperimente

### Opis projekta

Cilj projekta je razvoj jednostavnog frameworka za izvršavanje i evaluaciju eksperimenata mašinskog učenja. Framework omogućava kreiranje različitih ML modela, izbor evaluacione metrike, praćenje toka treniranja i mjerenje vremena izvršavanja.

Za demonstraciju je korišćen Iris skup podataka iz biblioteke Scikit-learn, koji sadrži podatke o tri vrste cvijeta irisa.

### Korišćeni obrasci dizajna

U projektu je implementirano pet obrazaca dizajna:

1. **Factory Pattern** – klasa `ModelFactory` omogućava kreiranje različitih modela: Logistic Regression, Decision Tree i K-Nearest Neighbors.
2. **Strategy Pattern** – omogućava izbor metrike za evaluaciju modela: Accuracy, Precision, Recall i F1-score.
3. **Observer Pattern** – omogućava praćenje toka eksperimenta i slanje obavještenja o početku i završetku treniranja i evaluacije.
4. **Template Method Pattern** – klasa `BaseExperiment` definiše osnovni redosljed koraka eksperimenta, dok konkretna klasa implementira učitavanje podataka.
5. **Decorator Pattern** – dekorator `measure_time` mjeri vrijeme izvršavanja eksperimenta bez izmjene njegove osnovne logike.

### Struktura projekta

```text
np-filip-starovlah/
│
├── src/
│   ├── __init__.py
│   │
│   ├── cijene.py
│   │
│   ├── rezervacije_monolitno.py
│   │
│   ├── rezervacije/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── protocols.py
│   │   ├── data_source.py
│   │   ├── reporter.py
│   │   ├── reservation_service.py
│   │   └── rezervacije.py
│   │
│   └── ml_eksperimenti/
│       ├── __init__.py
│       ├── model_factory.py
│       ├── strategies.py
│       ├── observers.py
│       ├── experiment.py
│       ├── decorators.py
│       └── main.py
│
├── tests/
│   ├── test_cijene.py
│   ├── test_rezervacije.py
│   └── test_ml_eksperimenti.py
│
├── .gitignore
├── pyproject.toml
└── README.md
```

### Arhitektura i tok izvršavanja


```mermaid
flowchart TB

    MAIN(["MAIN<br/>Pokretanje aplikacije"])

    subgraph CONFIG["1. KONFIGURACIJA"]
        direction LR
        IRIS["IrisExperiment"]
        MON["TrainingMonitor"]
        CONSOLE["ConsoleObserver"]
        ACC["AccuracyStrategy"]

        MON -->|"notify()"| CONSOLE
    end

    subgraph EXECUTION["2. TOK EKSPERIMENTA"]
        direction LR
        BASE["BaseExperiment<br/>run()"]
        DATA["Učitavanje Iris<br/>podataka"]
        SPLIT["Podjela podataka<br/>Train / Test"]
        TRAIN["Treniranje<br/>modela"]
        PRED["Predikcija"]
        EVAL["Evaluacija"]
        RESULT(["Konačni rezultat"])

        BASE --> DATA --> SPLIT --> TRAIN
        TRAIN --> PRED --> EVAL --> RESULT
    end

    subgraph PATTERNS["3. PRIMIJENJENI OBRASCI DIZAJNA"]
        direction LR

        FACTORY["FACTORY<br/>ModelFactory<br/><br/>Kreiranje ML modela"]

        STRATEGY["STRATEGY<br/>MetricStrategy<br/><br/>Izbor metrike:<br/>Accuracy, Precision,<br/>Recall, F1-score"]

        OBSERVER["OBSERVER<br/>Praćenje događaja<br/>i obavještavanje"]

        DECORATOR["DECORATOR<br/>measure_time()<br/><br/>Mjerenje vremena"]

    end

    MAIN --> IRIS
    MAIN --> MON
    MAIN --> CONSOLE
    MAIN --> ACC

    IRIS -. "nasljeđuje" .-> BASE

    TRAIN -. "koristi" .-> FACTORY
    EVAL -. "koristi" .-> STRATEGY
    BASE -. "šalje događaje" .-> MON
    MON -. "primjenjuje" .-> OBSERVER
    DECORATOR -. "obavija run()" .-> BASE

    classDef main fill:#17365D,stroke:#60A5FA,color:#FFFFFF,stroke-width:2px
    classDef execution fill:#164E63,stroke:#22D3EE,color:#FFFFFF,stroke-width:1.5px
    classDef factory fill:#365314,stroke:#A3E635,color:#FFFFFF
    classDef strategy fill:#713F12,stroke:#FACC15,color:#FFFFFF
    classDef observer fill:#581C87,stroke:#C084FC,color:#FFFFFF
    classDef decorator fill:#7F1D1D,stroke:#F87171,color:#FFFFFF
    classDef result fill:#14532D,stroke:#4ADE80,color:#FFFFFF,stroke-width:2px

    class MAIN main
    class IRIS,BASE,DATA,SPLIT,TRAIN,PRED,EVAL execution
    class FACTORY factory
    class STRATEGY,ACC strategy
    class MON,CONSOLE,OBSERVER observer
    class DECORATOR decorator
    class RESULT result
```


### Pokretanje projekta

Instalacija potrebne biblioteke:

```bash
python -m pip install scikit-learn
```

Pokretanje eksperimenta iz glavnog direktorijuma projekta:

```bash
python -m src.ml_eksperimenti.main
```

Pokretanje testova:

```bash
pytest -v
```

Provjera kvaliteta koda:

```bash
ruff check .
```

### Rezultati eksperimenta

Prilikom testiranja korišćen je Logistic Regression model i Accuracy metrika.

- Skup podataka: Iris
- Model: Logistic Regression
- Accuracy: 0.9667 (96,67%)
- Vrijeme izvršavanja: približno 0.0356 sekundi

Rezultati pokazuju da framework uspješno izvršava eksperiment, trenira model, vrši evaluaciju i prati vrijeme izvršavanja.

### Testiranje

Za provjeru funkcionalnosti implementirano je 10 testova koji obuhvataju:

- Kreiranje modela pomoću Factory obrasca.
- Provjeru ponašanja u slučaju nepoznatog modela.
- Izračunavanje evaluacionih metrika.
- Slanje obavještenja putem Observer obrasca.
- Izvršavanje eksperimenta nad Iris skupom podataka.
- Mjerenje vremena izvršavanja pomoću Decorator obrasca.

Ukupan rezultat testiranja kompletnog repozitorijuma: **17 uspješno izvršenih testova.**

### Korišćenje AI alata

AI alat je korišćen kao podrška tokom razvoja projekta, prvenstveno za istraživanje obrazaca dizajna, razumijevanje njihove primjene u Pythonu, predlaganje strukture projekta i pomoć pri pisanju testova.

Primjeri korišćenih promptova:

- Objasni kako se Factory obrazac može primijeniti za kreiranje različitih ML modela u Pythonu.
- Kako implementirati Strategy obrazac za različite evaluacione metrike mašinskog učenja?
- Objasni Observer obrazac i njegovu primjenu za praćenje toka treniranja modela.
- Kako implementirati Template Method obrazac za definisanje koraka ML eksperimenta?
- Kako pomoću Decorator obrasca mjeriti vrijeme izvršavanja funkcije?
- Predloži pytest testove za provjeru implementiranih obrazaca dizajna.

Predložena rješenja su analizirana, prilagođena strukturi projekta i provjerena kroz izvršavanje testova.



---

---

## Mini projekat 4 – Optimizacija i skaliranje

### Opis projekta

Cilj projekta je analiza i optimizacija performansi Python programa za obradu numeričkih podataka, kao i ispitivanje mogućnosti skaliranja obrade korišćenjem Dask biblioteke.

Za eksperiment je razvijena funkcija koja obrađuje numerički skup podataka i računa osnovne statističke pokazatelje:

- Minimalnu vrijednost.
- Maksimalnu vrijednost.
- Aritmetičku sredinu.
- Varijansu.

Implementacija je organizovana u zasebne module kako bi se omogućilo poređenje različitih pristupa obradi podataka.

### Korišćene tehnologije

- **Python** – osnovna implementacija algoritma.
- **NumPy** – optimizovana obrada numeričkih nizova.
- **Dask** – podjela velikih skupova podataka na particije i njihova obrada.
- **timeit** – mjerenje vremena izvršavanja.
- **cProfile** – profilisanje programa i identifikovanje dijelova koji najviše utiču na performanse.

### Profilisanje osnovne implementacije

Prva verzija funkcije implementirana je korišćenjem standardnih Python petlji. Za računanje statističkih pokazatelja korišćena su dva prolaska kroz listu podataka.

Za analizu performansi korišćeni su `timeit` i `cProfile`.

Profilisanje je pokazalo da funkcija `obradi_podatke` predstavlja značajan dio ukupnog vremena izvršavanja. Na osnovu toga, odlučeno je da se obrada optimizuje korišćenjem NumPy biblioteke.

Početno mjerenje izvršeno je nad skupom od 1.000.000 elemenata, a prosječno vrijeme izvršavanja iznosilo je 0,191287 sekundi.

### Optimizacija pomoću NumPy biblioteke

Napravljen je drugi pristup obradi podataka korišćenjem NumPy biblioteke.

Umjesto eksplicitnih Python petlji, za računanje statističkih vrijednosti korišćene su NumPy funkcije `min()`, `max()`, `mean()` i `var()`.

Mjerenje je izvršeno nad istim skupom od 1.000.000 elemenata.

| Implementacija | Vrijeme izvršavanja |
|---|---:|
| Osnovni Python | 0,191287 s |
| NumPy | 0,010524 s |

**Ostvareno ubrzanje: 18,18 puta.**

Rezultati obje implementacije provjereni su međusobnim poređenjem. Dobijene vrijednosti bile su jednake ili su imale zanemarljive razlike usljed numeričke preciznosti računanja decimalnih brojeva.

### Skaliranje pomoću Dask biblioteke

Nakon optimizacije pomoću NumPy biblioteke, izvršen je dodatni eksperiment nad većim skupom od 10.000.000 elemenata.

Za Dask je korišćena podjela podataka na 10 particija, pri čemu je svaka particija sadržala po 1.000.000 elemenata.

Za izvršavanje svih statističkih operacija korišćen je zajednički `dask.compute()` poziv.

Rezultati poređenja:

| Implementacija | Broj elemenata | Vrijeme |
|---|---:|---:|
| NumPy | 10.000.000 | 0,091618 s |
| Dask | 10.000.000 | 0,085983 s |

Dask je u ovom eksperimentu ostvario približno **1,07 puta bolje vrijeme izvršavanja** u odnosu na NumPy.

Rezultati su dodatno provjereni poređenjem izračunatih statističkih vrijednosti.

### Grafički prikaz rezultata

```mermaid
xychart-beta
    title "Poređenje vremena izvršavanja"
    x-axis ["Python 1M", "NumPy 1M", "NumPy 10M", "Dask 10M"]
    y-axis "Vrijeme (sekunde)" 0 --> 0.20
    bar [0.191287, 0.010524, 0.091618, 0.085983]
```

### Zaključak

Eksperiment je pokazao značaj optimizacije algoritama i korišćenja odgovarajućih biblioteka za obradu podataka.

NumPy implementacija ostvarila je približno 18 puta bolje vrijeme izvršavanja u odnosu na osnovnu Python implementaciju pri obradi jednog miliona elemenata.

Dodatnim eksperimentom nad deset miliona elemenata pokazano je da Dask može efikasno organizovati obradu podataka kroz particije. U izvršenom mjerenju ostvario je blago bolje vrijeme od NumPy implementacije.

Rezultati pokazuju da izbor tehnologije zavisi od veličine skupa podataka i načina obrade. NumPy je veoma efikasan za numeričke operacije nad nizovima, dok Dask pruža mogućnost organizovanja obrade većih skupova podataka kroz particije i potencijalnog distribuiranja izvršavanja.

### Korišćenje AI alata

AI alat korišćen je kao podrška tokom razvoja projekta, analize performansi, optimizacije koda i razumijevanja rada biblioteka NumPy i Dask.

Primjeri korišćenih promptova:

- Kako implementirati osnovnu funkciju za računanje statističkih pokazatelja u Pythonu?
- Kako koristiti cProfile i timeit za analizu performansi Python programa?
- Kako optimizovati obradu numeričkih podataka pomoću NumPy biblioteke?
- Kako koristiti Dask za podjelu velikog skupa podataka na particije?
- Kako uporediti vrijeme izvršavanja različitih implementacija i izračunati ostvareno ubrzanje?

Predložena rješenja su prilagođena strukturi projekta, a njihova ispravnost provjerena je izvršavanjem programa i testova.

---
```