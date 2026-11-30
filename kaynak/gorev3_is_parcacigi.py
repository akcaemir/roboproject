"""Gorev 3: Gorev 2'deki iletisimin IS PARCACIKLARI ile yapilmasi.

Is parcaciklari ayni surecin bellegini paylasir: Python nesnesini dogrudan
kuyruga koyariz, bayta cevirmeye (serilestirme) gerek yoktur.
Iki is parcacigi da AYNI PID'yi yazdirir.
"""
import os
import queue
import threading

kuyruk = queue.Queue()  # kendi kilidi var, eszamanlama bunun icinde


def alici():
    while True:
        veri = kuyruk.get()
        if veri is None:
            break
        print(f"[ALICI    PID={os.getpid()} TID={threading.get_native_id()}] aldi: {veri}")


t = threading.Thread(target=alici)
t.start()
for veri in [42, [1.2, 3.4, 5.6], (1.5, -2.25, "lidar_on")]:
    print(f"[GONDEREN PID={os.getpid()} TID={threading.get_native_id()}] gonderiyor: {veri}")
    kuyruk.put(veri)
kuyruk.put(None)
t.join()
