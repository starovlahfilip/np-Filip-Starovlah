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

## Mini projekat 4 – Testiran i obezbijeđen API

### Opis projekta

Cilj projekta je razvoj i testiranje REST API servisa za obračun cijene hotelske rezervacije. API je implementiran korišćenjem FastAPI frameworka i omogućava obračun ukupne cijene na osnovu broja noćenja, cijene po noćenju i odobrenog popusta.

Implementirana su dva endpoint-a:

- `POST /cijena` – obračunava ukupnu cijenu rezervacije.
- `GET /health` – provjerava dostupnost API servisa.

### Obračun cijene i validacija podataka

Za obračun cijene koristi se formula:

`ukupna_cijena = broj_noci * cijena_noci * (1 - popust)`

Prilikom prijema zahtjeva vrši se validacija ulaznih podataka:

- Broj noćenja mora biti između 1 i 30.
- Cijena po noćenju mora biti veća od nule i ne smije prelaziti 10.000.
- Popust mora biti u rasponu od 0 do 1 (0–100%).
- Neispravni podaci odbijaju se HTTP statusom `422`.

Za definisanje i validaciju ulaznih podataka korišćen je Pydantic, dok FastAPI obrađuje HTTP zahtjeve i formira odgovore.

### Testiranje API-ja

Za testiranje je korišćen `pytest` i FastAPI `TestClient`.

Implementirano je 8 testova koji obuhvataju:

1. Provjeru dostupnosti API-ja putem `/health`.
2. Obračun cijene bez popusta.
3. Obračun cijene sa popustom.
4. Minimalan dozvoljeni broj noćenja.
5. Maksimalan dozvoljeni broj noćenja.
6. Odbijanje zahtjeva sa nulom noćenja.
7. Odbijanje negativne cijene noćenja.
8. Odbijanje popusta većeg od 100%.

### Automatizovana provjera kvaliteta koda

Za automatizaciju provjera korišćen je GitHub Actions. Workflow se pokreće prilikom slanja izmjena na GitHub i prilikom kreiranja Pull Request-a.

U okviru CI procesa izvršavaju se:

- **Ruff** – provjera kvaliteta i stila Python koda.
- **Mypy** – statička provjera tipova.
- **Pytest** – automatsko izvršavanje testova.

### Bezbjednosni rizici i mjere zaštite

Identifikovani su sljedeći potencijalni rizici:

1. **Neispravni ulazni podaci** – mogu izazvati greške u obračunu ili neočekivano ponašanje aplikacije. Ublažavaju se validacijom podataka pomoću Pydantic modela i ograničavanjem dozvoljenih vrijednosti.

2. **Prevelik broj zahtjeva** – veliki broj zahtjeva u kratkom vremenskom periodu može opteretiti servis. U produkcionom okruženju rizik se može smanjiti uvođenjem ograničenja broja zahtjeva (rate limiting).

3. **Nezaštićena komunikacija** – prenos podataka bez enkripcije može omogućiti njihovo presretanje. U produkcionom okruženju potrebno je koristiti HTTPS protokol.

4. **Poznate ranjivosti biblioteka** – korišćenje zastarjelih ili ranjivih zavisnosti može ugroziti aplikaciju. Rizik se smanjuje redovnim provjerama i ažuriranjem biblioteka.

### Korišćenje AI alata

AI alat korišćen je kao podrška pri definisanju API endpoint-a, validaciji ulaznih podataka, pisanju testova i podešavanju automatizovanih provjera kvaliteta koda.

Primjeri korišćenih promptova:

- Kako implementirati REST API pomoću FastAPI frameworka?
- Kako definisati Pydantic modele za validaciju ulaznih podataka?
- Kako testirati FastAPI endpoint-e pomoću pytest i TestClient?
- Kako podesiti GitHub Actions za Ruff, Mypy i Pytest?
- Koji su najčešći bezbjednosni rizici kod jednostavnih REST API servisa?

Generisani kod je pregledan i provjeren praktičnim izvršavanjem testova i alata za kontrolu kvaliteta.

---

```