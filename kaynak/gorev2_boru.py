"""Gorev 2 - Yontem 1: BORU (pipe).

os.fork() ile iki ayri surec olusur. Ebeveyn yazar, cocuk okur.
Boru bir bayt akisidir: mesaj sinirlari yoktur. Bu yuzden her mesajin
basina [tur (1 bayt) | uzunluk (4 bayt)] basligi koyuyoruz.
"""
import os
import struct
from ortak import ornek_mesajlar, coz


def tam_oku(fd, n):
    """Borudan tam n bayt oku (read() daha az bayt dondurebilir)."""
    veri = b""
    while len(veri) < n:
        parca = os.read(fd, n - len(veri))
        if not parca:  # yazan taraf kapatti
            return None
        veri += parca
    return veri


oku_fd, yaz_fd = os.pipe()
pid = os.fork()

if pid == 0:
    # --- COCUK: alici ---
    os.close(yaz_fd)
    while True:
        baslik = tam_oku(oku_fd, 5)
        if baslik is None:
            break
        tur, uzunluk = struct.unpack("<BI", baslik)
        govde = tam_oku(oku_fd, uzunluk)
        print(f"[ALICI   PID={os.getpid()}] aldi: {coz(tur, govde)}", flush=True)
    os.close(oku_fd)
    os._exit(0)
else:
    # --- EBEVEYN: gonderen ---
    os.close(oku_fd)
    print(f"[GONDEREN PID={os.getpid()}] cocuk PID={pid}", flush=True)
    for tur, govde, aciklama in ornek_mesajlar():
        print(f"[GONDEREN PID={os.getpid()}] gonderiyor: {aciklama}", flush=True)
        os.write(yaz_fd, struct.pack("<BI", tur, len(govde)) + govde)
    os.close(yaz_fd)  # alici EOF gorur ve biter
    os.waitpid(pid, 0)  # zombi kalmasin
