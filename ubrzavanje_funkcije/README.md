## Tabela ubrzanja

| Metoda | n | Vrijeme (s) | Ubrzanje |
|---|---:|---:|---:|
| Python | 200000 | 0.012575 | 1.00x |
| NumPy | 200000 | 0.000713 | 17.62x |
| Python | 2000000 | 0.140942 | 1.00x |
| NumPy | 2000000 | 0.007900 | 17.84x |
| Dask | 2000000 | 0.017014 | 8.28x |

## Grafik ubrzanja

![Grafik ubrzanja](ubrzanje.png)

## Zaključak

Usko grlo Python funkcije je iteracija kroz generator
i računanje kvadrata. Mjerenje pomoću timeit-a pokazuje
da NumPy ubrzava izvršavanje 17.62 puta na manjem skupu
podataka i 17.84 puta na većem skupu podataka.

Dask obrađuje veći skup podataka u blokovima i postiže
ubrzanje od 8.28 puta u odnosu na Python.

Sve funkcije daju isti rezultat. Cilj ubrzanja
od najmanje 5 puta je ostvaren.

## Upotrijebljeni AI upiti

- Uzmi jednostavnu sporu funkciju u Pythonu:
  `def cpu_task(n): return sum(i * i for i in range(n))`
  i pronađi usko grlo pomoću timeit-a. Ubrzaj funkciju
  najmanje 5 puta pomoću NumPy-ja, uz isti rezultat.
  Zatim povećaj skup podataka, koristi Dask i izmjeri
  ubrzanje. Pojednostavi kod što je više moguće, bez nepotrebnih
  komplikacija, uz očuvanje svih zahtjeva zadatka.