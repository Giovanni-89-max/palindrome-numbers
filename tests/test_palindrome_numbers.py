import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from palindrome_numbers import (
    numero_a_base,
    base_a_numero,
    e_palindromo_str,
    genera_palindromi,
    estrai_numeri_palindromici,
    numeri_palindromici_primi,
    statistica_palindromi,
)


def test_numero_a_base_e_viceversa():
    for n, b in [(0, 10), (42, 2), (255, 16), (1000, 7)]:
        s = numero_a_base(n, b)
        assert base_a_numero(s, b) == n


def test_e_palindromo_str():
    assert e_palindromo_str("121")
    assert e_palindromo_str("1")
    assert not e_palindromo_str("123")


def test_genera_palindromi_una_cifra():
    # k=1: tutte le cifre da 1 a b-1 sono banalmente palindrome
    assert genera_palindromi(1, 10) == [str(n) for n in range(1, 10)]


def test_genera_palindromi_sono_tutti_palindromi():
    for k in range(1, 7):
        for s in genera_palindromi(k, 10):
            assert e_palindromo_str(s)
            assert len(s) == k
            assert s[0] != "0"


def test_conteggio_palindromi_base10_3_cifre():
    # I palindromi di 3 cifre in base 10 sono 9 * 10 = 90 (aba, a in 1..9, b in 0..9)
    numeri = estrai_numeri_palindromici(3, 10)
    assert len(numeri) == 90
    assert min(numeri) == 101
    assert max(numeri) == 999


def test_palindromi_pari_cifre_divisibili_per_11():
    # Fatto noto di teoria dei numeri: ogni palindromo con un numero
    # pari di cifre (in base 10) e' divisibile per 11.
    for k in (2, 4, 6):
        for n in estrai_numeri_palindromici(k, 10):
            assert n % 11 == 0


def test_numeri_palindromici_primi():
    numeri = estrai_numeri_palindromici(3, 10)
    primi = numeri_palindromici_primi(numeri)
    assert 101 in primi
    assert 111 not in primi  # 111 = 3 * 37


def test_statistica_palindromi_base10():
    n_pal, totali, prop, n_primi, prop_primi = statistica_palindromi(3, 10)
    assert n_pal == 90
    assert totali == 900
    assert round(prop, 4) == 0.1
    assert n_primi == 15


def test_statistica_multibase():
    n_pal, totali, prop, _, _ = statistica_palindromi(3, 2)
    assert n_pal == 2
    assert totali == 4
