from main import kali, kurang, tambah


def test_tambah():
    assert tambah(1, 2) == 3


def test_kurang():
    assert kurang(5, 3) == 2


def test_kali():
    assert kali(2, 3) == 6
