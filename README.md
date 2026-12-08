# Jumping on the Clouds in Python

## English

A Python practice exercise based on HackerRank's [Jumping on the Clouds challenge](https://www.hackerrank.com/challenges/jumping-on-the-clouds/problem). It finds the minimum number of one- or two-cloud jumps needed to cross a route while avoiding unsafe clouds. The original attempts were part of the [Python3 Personal collection](https://github.com/jcmloiacono/Python3-Personal) and are preserved in this repository's Git history.

A `0` represents a safe cloud and `1` an unsafe cloud. The route must start and end with `0`; the program also reports an error for an unreachable destination.

**Requirements:** Python 3.9 or later; no external packages are required.

```bash
python3 jumping_on_clouds.py 0010010
```

Output: `4`. The function can also be imported:

```python
from jumping_on_clouds import minimum_jumps

print(minimum_jumps([0, 0, 0, 0, 1, 0]))  # 3
```

## Italiano

Un esercizio di pratica in Python basato sulla [sfida Jumping on the Clouds di HackerRank](https://www.hackerrank.com/challenges/jumping-on-the-clouds/problem). Calcola il numero minimo di salti di una o due nuvole per attraversare un percorso evitando le nuvole pericolose. I tentativi originali facevano parte della [raccolta Python3 Personal](https://github.com/jcmloiacono/Python3-Personal) e sono conservati nella cronologia Git di questo repository.

`0` indica una nuvola sicura e `1` una nuvola pericolosa. Il percorso deve iniziare e terminare con `0`; il programma segnala un errore anche quando la destinazione non è raggiungibile.

**Requisiti:** Python 3.9 o successivo; non sono necessarie librerie esterne.

```bash
python3 jumping_on_clouds.py 0010010
```

Risultato: `4`. La funzione può essere importata:

```python
from jumping_on_clouds import minimum_jumps

print(minimum_jumps([0, 0, 0, 0, 1, 0]))  # 3
```
