# Visoko zmogljivo računalništvo
## Vzporedno urejanje - sodo liho urejanje (angl. Odd-Even Sort)

### Predstavitev problema

Sodo liho urejanje (angl. Odd-even sort) je vzporedni sortirni algoritem, kjer se globalno urejanje doseže z več zaporednimi primerjavami med sosednjimi elementi. Ideja je, da vsak proces hrani del podatkov (angl. chunk), nato pa v izmeničnih korakih primerjamo chunke podatkov pri sosednjih procesi. Po vsaki izmenjavi se del podatkov uredi na levo ali desno, dokler celoten seznam ni urejen.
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

Meritve so bile opravljene na procesorju: AMD Ryzen 5600x, z naloženim CachyOS Linux. Procesor ima le 6 jeder, vendar pri merjenju smo se držali, da merimo po jedrih, ki so potence števila 2. V tem primeru je to 1, 2 in 4, za 8 ali več procesorjev žal nemoremo izmeriti čas na temu računalniku. 

### Čas merjenja urejanja na 1 procesorju 

| Implementacija                  | Število elementov (N) | 1. zagon [s]      | 2. zagon [s]       | 3. zagon [s]       | Povprečje [s] | 
|---------------------------------|-----------------------|-------------------|--------------------|--------------------|---------------|
| Python: sorted()                | 1024 * 1024 * 128     | 124.04169392585754 | 121.3526246547699 | 123.7221691608429 | 123.038829247  |
| Numpy: \*zgolj kot zanimivost | 1024 * 1024 * 128     | 1.850555419921875 | 1.8266305923461914 | 1.8001322746276855 | 1.8257727623  |

### Čas merjenja urejanja na 2 procesorjih

| Implementacija | Število elementov (N) | 1. zagon [s]      | 2. zagon [s]       | 3. zagon [s]       | Povprečje [s] | 
|----------------|-----------------------|-------------------|--------------------|--------------------|---------------|
| MPI4PY         | 1024 * 1024 * 128     | 17.228549817 | 17.163166318 | 17.644399323 | 17.3453718193  |
| MPI4PY + NUMBA | 1024 * 1024 * 128     | 1.0163001300000003 | 0.7900379440000003 |  0.784185769 | 0.86350794766  |

### Čas merjenja urejanja na 4 procesorjih

| Implementacija | Število elementov (N) | 1. zagon [s]      | 2. zagon [s]       | 3. zagon [s]       | Povprečje [s] | 
|----------------|-----------------------|-------------------|--------------------|--------------------|---------------|
| MPI4PY         | 1024 * 1024 * 128     | 34.192627769 | 36.035159925 | 35.241846358000004 | 35.156544684  |
| MPI4PY + NUMBA | 1024 * 1024 * 128     | 1.2151466709999998 | 0.9752828849999999 |  0.9713239929999999 | 1.05391784967  |

---

## Izračun metrik

### Pospešek (angl. Speedup)

`S(p) = T(1) / T(p)`

- p ... število procesorjev
- S(p) ... pohitiritev (angl. speedup) na p-procesorjih
- S(1) ... čas na 1 procesorju
- S(p) ... čas na p procesorjih


#### MPI4PY:

- S(2) = T(1) / T(2) = 123.038829247 / 17.3453718193 = 7.09346738305
- S(4) = T(1) / T(4) = 123.038829247 / 35.156544684 = 3.49974180776

#### MPI4PY + NUMBA:
- S(2) = T(1) / T(2) = 123.038829247 / 0.86350794766 = 142.487199545
- S(4) = T(1) / T(4) = 123.038829247 / 1.05391784967 = 116.744231332

---

### Karp–Flattova metrika


`e = ( (1/S(p)) - (1/p) ) / (1 - (1/p))`

- e ... Karp–Flattova metrika
- p ... število procesorjev
- S(p) ... pohitiritev (angl. speedup) na p-procesorjih

#### MPI4PY:

- e(2) = ( (1/S(2)) - (1/2) ) / (1 - (1/2) ) =  ( (1/7.09346738305) - (1/2) ) / (1 - (1/2)) = -0.71805044106
- e(4) = ( (1/S(4)) - (1/4) ) / (1 - (1/4) ) =  ( (1/3.49974180776) - (1/4) ) / (1 - (1/4)) = 0.04764715224

#### MPI4PY + NUMBA:

- e(2) = ( (1/S(2)) - (1/2) ) / (1 - (1/2) ) =  ( (1/142.487199545) - (1/2) ) / (1 - (1/2)) = -0.98596365142
- e(4) = ( (1/S(4)) - (1/4) ) / (1 - (1/4) ) =  ( (1/116.744231332) - (1/4) ) / (1 - (1/4)) = -0.32191235502


---

## Interpretacija rezultatov


Iz rezultatov lahko sklepamo naslednje:
* Pri implementaciji: `MPI4PY`, smo dosegli približno 7x pohitritev pri 2 procesih ter približno 3.5x pri 4 procesih. 
Karp-Flattova matrika je pokazala vrednost -0.71805044106 pri 2 procesih, kar pomeni superlinearno pohitritev.
Pri 4 procesih imamo vrednost Karp-Flattove matrike 0.04764715224, kar je bližje 0, kar pomeni zelo majhen efektivni serijski delež in dobro skalabilnost.
* Pri implementaciji: `MPI4PY` in `NUMBA`, so rezultati rezultati bistveno hitrejši.
Dosegli smo približno 142× pohitritev pri 2 procesih ter približno 116× pri 4 procesih.
Karp–Flattova metrika je v obeh primerih negativna (-0.98596365142 in -0.32191235502), kar ponovno pomeni superlinearno pohitritev.
To kaže, da dobljena pohitritev ni posledica zgolj paralelizacije, temveč tudi optimizacij, ki jih prinese `NUMBA`, kot so JIT (angl. Just-In-Time) prevajanje ter boljša izraba cache-a.

Zanimivo je, da smo pri 2 procesih dosegli večjo pohitritev kot pri 4 procesih. Razlog za to je najverjetneje povečan MPI overhead pri večjem številu procesov, predvsem zaradi dodatne komunikacije, sinhronizacije ter distribucije podatkov med procesi. Pri 4 procesih se zato več časa porabi za komunikacijo med procesi namesto za samo računanje oz. urejanje in zlivanje podatkov.
