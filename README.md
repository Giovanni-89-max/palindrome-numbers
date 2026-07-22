# palindrome-numbers

Generazione, analisi statistica ed esportazione di numeri palindromici
(o "riflessi") in una base arbitraria.

Un numero palindromico e' un numero le cui cifre, scritte in base `b`,
si leggono allo stesso modo da sinistra a destra e da destra a sinistra
(es. `121`, `3443`, o `10101` in base 2).

[Prova la demo interattiva](https://TUO-USERNAME.github.io/palindrome-numbers/demo/)
(sostituisci `TUO-USERNAME` dopo aver pubblicato il repo e attivato GitHub Pages).

## Cosa fa

- genera tutti i palindromi di `k` cifre in una base `b` qualsiasi
- verifica quali sono numeri primi (in base 10)
- calcola statistiche: quanti palindromi esistono su `k` cifre e che
  percentuale rappresentano sul totale dei numeri possibili
- esporta i risultati in CSV o TXT

## Installazione

```bash
pip install -r requirements.txt
```

## Uso

Come script standalone (stampa esempi e statistiche):

```bash
python palindrome_numbers.py
```

Come libreria:

```python
from palindrome_numbers import estrai_numeri_palindromici, statistica_palindromi

# tutti i palindromi di 4 cifre in base 10
print(estrai_numeri_palindromici(4, 10))

# statistiche: (# palindromi, # totali, % palindromi, # primi, % primi)
print(statistica_palindromi(4, 10))
```

## Test

```bash
pip install pytest
pytest
```

## Alcuni fatti di teoria dei numeri verificati dal codice

- ogni palindromo con un numero pari di cifre e' divisibile per 11
  (conseguenza diretta della simmetria delle cifre)
- la percentuale di palindromi sul totale dei numeri possibili cala
  esponenzialmente all'aumentare delle cifre

## Perche' i palindromi contano davvero (fuori dal lotto)

Al di la' della curiosita' matematica, le sequenze palindromiche sono
un concetto reale e usato in altri campi — per esempio in biologia
molecolare, dove gli enzimi di restrizione riconoscono specifiche
sequenze palindromiche di DNA. Questo repo si limita pero' alla parte
di teoria dei numeri: generazione, conteggio e verifica di primalita'.

## Licenza

MIT — vedi [LICENSE](LICENSE).
