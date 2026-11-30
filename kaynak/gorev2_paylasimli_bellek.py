"""Gorev 2 - Yontem 2: PAYLASIMLI BELLEK.

Iki ayri surec (multiprocessing.Process) ayni bellek bolgesini esler.
Bellek sadece bir bayt alanidir; kim ne zaman yazdi bilgisi yoktur.
Okuyucunun yarim yazilmis veriyi okumamasi icin iki semafor kullaniyoruz:
  bos  -> yazici yazabilir
  dolu -> okuyucu okuyabilir
Bolge duzeni: [tur (1 bayt) | uzunluk (4 bayt) | govde ...]
"""
import os
import struct
from multiprocessing import Process, Semaphore, shared_memory
from ortak import ornek_mesajlar, coz

BOYUT = 4096


def okuyucu(ad, bos, dolu, adet):
    shm = shared_memory.SharedMemory(name=ad)
    for _ in range(adet):
        dolu.acquire()  # yazici bitirene kadar bekle
        tur, uzunluk = struct.unpack_from("<BI", shm.buf, 0)
        govde = bytes(shm.buf[5:5 + uzunluk])
        bos.release()  # bolge tekrar yazilabilir
        print(f"[ALICI   PID={os.getpid()}] aldi: {coz(tur, govde)}", flush=True)
    shm.close()


if __name__ == "__main__":
    shm = shared_memory.SharedMemory(create=True, size=BOYUT)
    bos, dolu = Semaphore(1), Semaphore(0)
    mesajlar = ornek_mesajlar()

    p = Process(target=okuyucu, args=(shm.name, bos, dolu, len(mesajlar)))
    p.start()
    print(f"[GONDEREN PID={os.getpid()}] alici PID={p.pid}, bolge={shm.name}", flush=True)

    for tur, govde, aciklama in mesajlar:
        bos.acquire()  # okuyucu onceki mesaji alana kadar bekle
        print(f"[GONDEREN PID={os.getpid()}] yaziyor: {aciklama}", flush=True)
        struct.pack_into("<BI", shm.buf, 0, tur, len(govde))
        shm.buf[5:5 + len(govde)] = govde
        dolu.release()  # yazma bitti, okuyucu okuyabilir

    p.join()
    shm.close()
    shm.unlink()  # /dev/shm altindaki bolgeyi sil
