"""Gorev 2: iki yontemin de kullandigi serilestirme (bayta cevirme) fonksiyonlari.

Bayt sirasini '<' (little-endian) ile sabitliyoruz; boylece x86_64 ve ARM ayni
baytlari ayni sekilde okur.
"""
import struct

# Mesaj turleri
TAMSAYI, DIZI, YAPI = 1, 2, 3


def paketle_tamsayi(n):
    # i = 4 baytlik isaretli tamsayi
    return struct.pack("<i", n)


def coz_tamsayi(b):
    return struct.unpack("<i", b)[0]


def paketle_dizi(liste):
    # Once eleman sayisi (I), sonra float'lar (f). Alici boyu boyle ogrenir.
    return struct.pack("<I", len(liste)) + struct.pack(f"<{len(liste)}f", *liste)


def coz_dizi(b):
    n = struct.unpack_from("<I", b, 0)[0]
    return list(struct.unpack_from(f"<{n}f", b, 4))


def paketle_yapi(x, y, ad):
    ad_b = ad.encode("utf-8")
    # x, y: double (d); sonra metnin uzunlugu (I) ve metnin kendisi
    return struct.pack("<ddI", x, y, len(ad_b)) + ad_b


def coz_yapi(b):
    x, y, n = struct.unpack_from("<ddI", b, 0)
    ad = b[20:20 + n].decode("utf-8")  # 8 + 8 + 4 = 20 bayt baslik
    return x, y, ad


def coz(tur, govde):
    if tur == TAMSAYI:
        return coz_tamsayi(govde)
    if tur == DIZI:
        return coz_dizi(govde)
    return coz_yapi(govde)


def ornek_mesajlar():
    """Gonderilecek uc veri: (tur, govde_baytlari, aciklama)."""
    import random
    lidar = [round(random.uniform(0.1, 10.0), 2) for _ in range(random.randint(5, 10))]
    return [
        (TAMSAYI, paketle_tamsayi(42), "tamsayi 42"),
        (DIZI, paketle_dizi(lidar), f"{len(lidar)} elemanli float dizi"),
        (YAPI, paketle_yapi(1.5, -2.25, "lidar_on"), "yapi (1.5, -2.25, 'lidar_on')"),
    ]
