# Visoko zmogljivo računalništvo
## Vzporedno urejanje - sodo liho urejanje (angl. Odd-Even Sort)

### Predstavitev problema

Sodo liho urejanje (angl. Odd-even sort) je vzporedni sortirni algoritem, kjer se globalno urejanje doseže z več zaporednimi primerjavami med sosednjimi elementi. 
Ideja je, da vsak proces hrani del podatkov (angl. chunk), nato pa v izmeničnih korakih primerjamo chunke podatkov pri sosednjih procesi. 
Po vsaki izmenjavi se del podatkov uredi na levo ali desno, dokler celoten seznam ni urejen.
Problem smo rešili po naslednji psevdo kodi: 

```text
razdeli chunke podatkov (array-a) med procesi

uredi lokalno svoj chunk podatkov

for phase in range(ST_PROCESOV):
    določi soseda, ki mu boš poslal chunk
    chunk exchange
    združi podtabeli v eno

poberi rezultate
```

Določanje soseda procesa (levega ali desnega) se opravi glede na trenutno iteracijo zanke (ali je liha ali soda), ter glede na id (rank) procesa. 
Ideja je da v sodih iteracijah v kolikor je trenutni rank procesa sod, izberemo desnega soseda ali pa v lihih iteracijah lihi rank. 
V ostalih primerih izberemo levega soseda.

Združevanje podtabel smo si pomagali z idejo merge sorta, kjer iz dveh že urejenih tabel združimo v eno.
Pri združevanju moramo paziti iz katere strani bomo združevali števila v tabelo, glede na rank procesa.
Ideja je da, želimo da procesi z manjšim rankom urejanjo manjše vrednosti, kot procesi z večjim rankom pa večja.


#### Namestitev knjižnic in orodij

V kolikor razvijate na Debian / Ubuntu operacijskih sistemih so potrebne naslednje knjižnice:

```bash
sudo apt update
sudo apt install libopenmpi-dev python3-mpi4py python3-numpy -y

# Pripravite si python virtual environment (odvisno kar uporabljate: venv, conda...)
pip install -r requirements.txt 
```

#### Zagon 

V kolikor želite spremeniti parametre kot npr. število elementov, generator naključnih vrenosti v tabeli, odprite datoteko in popravite parameter `N` in/ali `SEED`.
Za zagon programa uporabite naslednji ukaz:

```bash
mpirun -np 4 python parallel-sort.py # mpirun -np ŠT_PROCESOV python parallel-sort.py
```

---

## Analiza zmogljivosti

Izmerili smo čase treh zagonov MPI programa z različnim številom procesom in velikostjo tabele (podatkov), ter nato izračunali povprečje.
Prav tako smo izmerili tudi čas Pythonovega serijskega sorta ter sorta z uporabo Numbe. 

### Čas merjenja urejanja na 1 procesu 

| Število elementov (N) | 1. zagon [s] | 2. zagon [s] | 3. zagon [s] | Povprečje [s] | 
|-----------------------|--------------|--------------|--------------|---------------|
| 1024 * 1024 * 32      | 2.47         | 2.46         | 2.47         | 2.47          |
| 1024 * 1024 * 64      | 5.18         | 5.22         | 5.22         | 5.21          |
| 1024 * 1024 * 128     | 10.81        | 10.92        | 10.8         | 10.84         |

### Čas merjenja urejanja na 2 procesih

| Število elementov (N) | 1. zagon [s] | 2. zagon [s] | 3. zagon [s] | Povprečje [s] | 
|-----------------------|--------------|--------------|--------------|---------------|
| 1024 * 1024 * 32      | 2.05         | 2.05         | 2.03         | 2.04          |
| 1024 * 1024 * 64      | 4.26         | 4.29         | 4.25         | 4.27          |
| 1024 * 1024 * 128     | 8.68         | 8.76         | 8.71         | 8.72          |

### Čas merjenja urejanja na 4 procesih

| Število elementov (N) | 1. zagon [s] | 2. zagon [s] | 3. zagon [s] | Povprečje [s] | 
|-----------------------|--------------|--------------|--------------|---------------|
| 1024 * 1024 * 32      | 1.77         | 1.73         | 1.88         | 1.79          |
| 1024 * 1024 * 64      | 3.94         | 3.86         | 3.84         | 3.88          |
| 1024 * 1024 * 128     | 7.61         | 7.59         | 7.58         | 7.59          |

### Čas merjenja urejanja na 8 procesih

| Število elementov (N) | 1. zagon [s] | 2. zagon [s] | 3. zagon [s] | Povprečje [s] | 
|-----------------------|--------------|--------------|--------------|---------------|
| 1024 * 1024 * 32      | 2.61         | 2.67         | 2.76         | 2.68          |
| 1024 * 1024 * 64      | 5.17         | 5.18         | 5.37         | 5.24          |
| 1024 * 1024 * 128     | 12.64        | 12.77        | 12.04        | 12.48         |


### Čas merjenja urejanja (serijsko)

| Število elementov (N) | 1. zagon [s] | 2. zagon [s] | 3. zagon [s] | Povprečje [s] | 
|-----------------------|--------------|--------------|--------------|---------------|
| 1024 * 1024 * 32      | 2.43         | 2.44         | 2.45         | 2.44          |
| 1024 * 1024 * 64      | 5.14         | 5.15         | 5.12         | 5.14          |
| 1024 * 1024 * 128     | 10.78        | 10.77        | 10.76        | 10.77         |


### Čas merjenja urejanja (Numba)

| Število elementov (N) | 1. zagon [s] | 2. zagon [s] | 3. zagon [s] | Povprečje [s] | 
|-----------------------|--------------|--------------|--------------|---------------|
| 1024 * 1024 * 32      | 4.17         | 4.03         | 4.04         | 4.08          |
| 1024 * 1024 * 64      | 7.27         | 7.32         | 7.36         | 7.32          |
| 1024 * 1024 * 128     | 13.98        | 14.57        | 14.45        | 14.33         |

---


Naslednji grafi prikazujejo povprečni čas urejanja podatkov v primerjavi z število procesov v odvisnosti od velikosti tabele.


![sort-32](./report/sort/so-32.png)

![sort-32](./report/sort/so-32-w.png)

---

![sort-64](./report/sort/so-64.png)

![sort-64](./report/sort/so-64-w.png)

---

![sort-128](./report/sort/so-128.png)

![sort-128](./report/sort/so-128-w.png)

---

## Izračun metrik

### Pospešek (angl. Speedup)

`S(p) = T(1) / T(p)`

- p ... število procesorjev
- S(p) ... pohitiritev (angl. speedup) na p-procesorjih
- S(1) ... čas na 1 procesorju
- S(p) ... čas na p procesorjih

 
#### Pohitritev za velikost tabele: 1024 * 1024 * 32


| Št. procesov | Pohitritev: S(p) | 
|--------------|------------------|
| 1            | 1.00             |
| 2            | 1.21             |
| 4            | 1.38             |
| 8            | 0.92             |


![speedup-32](./report/speedup/s-32.png)


![speedup-w-32](./report/speedup/s-32-w.png)


---


#### Pohitritev za velikost tabele: 1024 * 1024 * 64

| Št. procesov | Pohitritev: S(p) | 
|--------------|------------------|
| 1            | 1.00             |
| 2            | 1.22             |
| 4            | 1.34             |
| 8            | 0.99             |


![speedup-64](./report/speedup/s-64.png)


![speedup-w-64](./report/speedup/s-64-w.png)


---

#### Pohitritev za velikost tabele: 1024 * 1024 * 128

| Št. procesov | Pohitritev: S(p) | 
|--------------|------------------|
| 1            | 1.00             |
| 2            | 1.24             |
| 4            | 1.43             |
| 8            | 0.87             |


![speedup-128](./report/speedup/s-128.png)


![speedup-w-128](./report/speedup/s-128-w.png)

---

#### Pohitritev (serijsko, Numba)

##### 1024 * 1024 * 32

| Implementacija | Pohitritev: S(p) | 
|----------------|------------------|
| Serijska       | 1.00             |
| Numba          | 0.60             |


##### 1024 * 1024 * 64

| Implementacija | Pohitritev: S(p) | 
|----------------|------------------|
| Serijska       | 1.00             |
| Numba          | 0.70             |

##### 1024 * 1024 * 128

| Implementacija | Pohitritev: S(p) | 
|----------------|------------------|
| Serijska       | 1.00             |
| Numba          | 0.75             |


Dejansko ne gre za pohitritev.

---

### Karp–Flattova metrika


`e = ( (1/S(p)) - (1/p) ) / (1 - (1/p))`

- e ... Karp–Flattova metrika
- p ... število procesorjev
- S(p) ... pohitiritev (angl. speedup) na p-procesorjih

#### Karp–Flattova metrika za velikost tabele: 1024 * 1024 * 32

| Št. procesov | Karp–Flattova metrika: e | 
|--------------|--------------------------|
| 2            | 0.65                     |
| 4            | 0.63                     |
| 8            | 1.10                     |


![Karp–Flattova-metrika-32](./report/karp-flatt/kf-32.png)


![Karp–Flattova-metrika-w-32](./report/karp-flatt/kf-32-w.png)


---


#### Karp–Flattova metrika za velikost tabele: 1024 * 1024 * 64


| Št. procesov | Karp–Flattova metrika: e | 
|--------------|--------------------------|
| 2            | 0.64                     |
| 4            | 0.66                     |
| 8            | 1.01                     |


![Karp–Flattova-metrika-64](./report/karp-flatt/kf-64.png)


![Karp–Flattova-metrika-w-64](./report/karp-flatt/kf-64-w.png)

--- 

#### Karp–Flattova metrika za velikost tabele: 1024 * 1024 * 128


| Št. procesov | Karp–Flattova metrika: e | 
|--------------|--------------------------|
| 2            | 0.61                     |
| 4            | 0.60                     |
| 8            | 1.17                     |


![Karp–Flattova-metrika-128](./report/karp-flatt/kf-128.png)


![Karp–Flattova-metrika-w-128](./report/karp-flatt/kf-128-w.png)


---

## Interpretacija rezultatov


### Splošne ugotovitve

Rezultati meritev jasno kažejo omejeno skalabilnost algoritma sodo-lihega urejanja pri MPI implementaciji. 
Pri uporabi 2 in 4 procesov opazimo določeno pohitritev glede na izvajanje z enim procesom, vendar je izboljšava relativno majhna. 
Pri 8 procesih se čas izvajanja ponovno poveča in v vseh primerih postane celo slabši od izvajanja z enim procesom.

To kaže, da pri večjem številu procesov komunikacijski overhead in sinhronizacija med procesi prevladujeta nad koristjo paralelizacije. 
Sodo liho urejanje zahteva veliko število komunikacijskih korakov med sosednjimi procesi, saj se po vsaki fazi izvaja izmenjava podatkov in sinhronizacija. 
Zaradi tega se strošek komunikacije z večanjem števila procesov hitro povečuje.

### Primerjava serijskega sorta z Numbo

Posebej zanimiva je primerjava z lokalnim izvajanjem na enem procesorju. 
Meritve kažejo, da je izvedba z uporabo Numba (uporaba dekoratorja `@njit`) počasnejša od običajne serijske implementacije z uporabo `array.sort()`. 
Razlog za to je predvsem v tem, da Pythonova metoda `sort()` uporablja zelo optimizirano implementacijo v programskem jeziku C, medtem ko Numba v tem primeru ne prinese večje prednosti, ker predstavlja predvsem t.i. wrapper okoli že obstoječe operacije sortiranja. 
Posledično dodatna JIT "optimizacija" ne izboljša dejanske učinkovitosti sortiranja.


### Zaključek

Rezultati zato dobro demonstrirajo:

* vpliv komunikacijskega overheada v MPI,
* omejitve algoritma sodo lihega urejanja,
* zmanjševanje učinkovitosti pri večjem številu procesov.

Karp–Flattova metrika dodatno potrjuje prisotnost velikega deleža komunikacijskega oziroma neparalelizabilnega dela algoritma. 
Visoke vrednosti metrike kažejo, da se z večanjem števila procesov povečuje predvsem overhead in ne dejanska računska učinkovitost.


