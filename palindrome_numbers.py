# =============================================================
#  NUMERI PALINDROMICI (RIFLESSI) IN BASE ARBITRARIA
#  Generazione, analisi statistica ed esportazione.
# =============================================================
#
# Un numero palindromico (o "riflesso") e' un numero le cui cifre,
# scritte in una certa base b, si leggono allo stesso modo da
# sinistra a destra e da destra a sinistra (es. 121, 3443, ecc.).
#
# Questo modulo permette di:
#   - generare tutti i palindromi di k cifre in base b
#   - verificare quali di essi sono numeri primi (in base 10)
#   - calcolare statistiche (quanti palindromi esistono su k cifre,
#     che percentuale rappresentano sul totale dei numeri possibili)
#   - esportare i risultati in CSV/TXT
#
# Dipendenze: sympy (per il test di primalita').
#   pip install -r requirements.txt
#
# =============================================================

import csv
from sympy import isprime
from typing import List, Tuple

# =================== FUNZIONI DI BASE ==========================

_CIFRE = "0123456789abcdefghijklmnopqrstuvwxyz"


def numero_a_base(n: int, b: int) -> str:
    """Ritorna la rappresentazione di n in base b come stringa di cifre.

    Supporta basi da 2 a 36 (cifre 0-9 seguite da a-z per i valori 10-35),
    coerentemente con int(s, b) usato da base_a_numero.
    """
    if b < 2 or b > 36:
        raise ValueError("La base deve essere compresa tra 2 e 36")
    if n == 0:
        return '0'
    cifre = []
    while n > 0:
        cifre.append(_CIFRE[n % b])
        n //= b
    return ''.join(reversed(cifre))


def base_a_numero(s: str, b: int) -> int:
    """Ritorna il valore decimale di una stringa s rappresentata in base b."""
    return int(s, b)


def e_palindromo_str(s: str) -> bool:
    """Verifica se una stringa di cifre e' palindroma."""
    return s == s[::-1]


def genera_palindromi(k: int, b: int) -> List[str]:
    """
    Genera tutti i numeri palindromici di k cifre in base b
    (come stringhe di cifre in base b).

    - Se k e' dispari, la "meta' iniziale" include la cifra centrale.
    - La prima cifra non puo' essere 0 (altrimenti non sarebbe un
      numero di k cifre).
    """
    if k < 1 or b < 2:
        return []

    meta = (k + 1) // 2
    palindromi = []
    primo = b ** (meta - 1)
    ultimo = b ** meta

    for i in range(primo, ultimo):
        parte_iniziale = numero_a_base(i, b).zfill(meta)
        if k % 2 == 0:
            palindromo = parte_iniziale + parte_iniziale[::-1]
        else:
            palindromo = parte_iniziale + parte_iniziale[:-1][::-1]
        palindromi.append(palindromo)
    return palindromi


def estrai_numeri_palindromici(k: int, b: int) -> List[int]:
    """Ritorna la lista degli interi positivi palindromici a k cifre in base b."""
    palindromi = genera_palindromi(k, b)
    return [base_a_numero(s, b) for s in palindromi]


def numeri_palindromici_primi(lista: List[int]) -> List[int]:
    """Filtra i numeri palindromici che sono primi (in base 10)."""
    return [n for n in lista if isprime(n)]


# =================== ANALISI STATISTICHE ========================

def statistica_palindromi(k: int, b: int) -> Tuple[int, int, float, int, float]:
    """
    Restituisce:
    (conteggio palindromi, conteggio totali possibili, proporzione,
     conteggio primi, proporzione primi)

    Il conteggio primi ha senso solo in base 10 (isprime lavora sul
    valore decimale); per altre basi viene restituito "-".
    """
    palindromi = estrai_numeri_palindromici(k, b)
    totali = (b - 1) * (b ** (k - 1))
    num_primi = len(numeri_palindromici_primi(palindromi)) if b == 10 else "-"
    prop_palindromi = len(palindromi) / totali if totali > 0 else 0
    prop_primi = (
        num_primi / len(palindromi)
        if len(palindromi) > 0 and num_primi != "-"
        else "-"
    )
    return (len(palindromi), totali, prop_palindromi, num_primi, prop_primi)


# =================== ESPORTAZIONE FILE ==========================

def esporta_csv(lista: List[int], nomefile: str, b: int) -> None:
    """Esporta l'elenco dei numeri palindromici in un file CSV."""
    with open(nomefile, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["numero decimale", f"rappresentazione in base {b}"])
        for n in lista:
            writer.writerow([n, numero_a_base(n, b)])


def esporta_txt(lista: List[int], nomefile: str, b: int) -> None:
    """Esporta l'elenco dei numeri palindromici in un file TXT."""
    with open(nomefile, "w", encoding="utf-8") as f:
        f.write(f"Numeri palindromici in base {b}:\n")
        for n in lista:
            f.write(f"{n} ({numero_a_base(n, b)})\n")


# =================== DIAGRAMMI ASCII ============================

def diagramma_struttura(k: int) -> None:
    """Stampa un diagramma ASCII della struttura di un numero palindromico."""
    meta = (k + 1) // 2
    dx = "   ".join([f"d{i+1}" for i in range(meta)])
    if k % 2 == 0:
        sx = dx + "   " + "   ".join([f"d{i+1}" for i in reversed(range(meta))])
    else:
        sx = dx + "   " + "   ".join([f"d{i+1}" for i in reversed(range(meta - 1))])
    print("Struttura di un numero palindromico di", k, "cifre:")
    print(sx)
    print("^".rjust(7 * meta) + "| (asse di simmetria)\n")


# =================== ESEMPI E OUTPUT ============================

def esempi(klist: List[int], blist: List[int], lim: int = 5) -> None:
    """Stampa alcuni esempi di numeri palindromici e di palindromi primi."""
    for b in blist:
        for k in klist:
            numeri = estrai_numeri_palindromici(k, b)
            primi = numeri_palindromici_primi(numeri) if b == 10 else []
            print(f"\nBase {b}, {k} cifre:")
            print(f"Primi {lim} numeri palindromici:")
            for n in numeri[:lim]:
                marcatore = "  <-- primo" if (b == 10 and n in primi) else ""
                print(f"  {n} (base {b}: {numero_a_base(n, b)}){marcatore}")
            if b == 10:
                print(f"Primi {lim} palindromi primi:")
                for p in primi[:lim]:
                    print(f"  {p}")
            print("-" * 35)


# =================== INTERFACCIA PRINCIPALE =====================

def main():
    print("=" * 70)
    print("NUMERI PALINDROMICI IN BASE ARBITRARIA")
    print("=" * 70)

    print("\nEsempio di struttura di un numero palindromico a 5 cifre:")
    diagramma_struttura(5)

    klist = [3, 4, 5]
    blist = [2, 10]
    esempi(klist, blist)

    print("\nStatistiche in base 10 (k = 3..7 cifre):")
    print("k | # palindromi | # totali | % palindromi | # primi | % primi")
    for k in range(3, 8):
        n_pal, tot, prop, nprimi, propprimi = statistica_palindromi(k, 10)
        prop_txt = f"{100 * prop:.4f}%" if tot > 0 else "-"
        propprimi_txt = f"{100 * propprimi:.4f}%" if propprimi != "-" else "-"
        print(f"{k} | {n_pal:>12} | {tot:>8} | {prop_txt:>12} | {str(nprimi):>7} | {propprimi_txt:>8}")

    print("\nAnalisi multibase (k=3, b=2..6):")
    print("b | # palindromi | # totali | % palindromi")
    for b in range(2, 7):
        n_pal, tot, prop, _, _ = statistica_palindromi(3, b)
        prop_txt = f"{100 * prop:.4f}%" if tot > 0 else "-"
        print(f"{b} | {n_pal:>12} | {tot:>8} | {prop_txt:>12}")

    print("\nEsempio di esportazione (CSV/TXT), base 10, k=4 cifre:")
    numeri_4c = estrai_numeri_palindromici(4, 10)
    esporta_csv(numeri_4c, "palindromi_k4_base10.csv", 10)
    esporta_txt(numeri_4c, "palindromi_k4_base10.txt", 10)
    print("  -> File creati: palindromi_k4_base10.csv, palindromi_k4_base10.txt")

    print("\nFine.")


if __name__ == "__main__":
    main()
