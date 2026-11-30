"""Gorev 3: SIGINT / SIGTERM / SIGKILL.

Calistir, sonra baska terminalde:
  kill -s SIGINT  <PID>
  kill -s SIGTERM <PID>
  kill -s SIGKILL <PID>
SIGINT ve SIGTERM yakalanir, temizlik yapilir. SIGKILL yakalanamaz.
"""
import os
import signal
import sys
import time


def kapat(signum, frame):
    print(f"\n[PID={os.getpid()}] {signal.Signals(signum).name} alindi -> temizlik yapiliyor "
          "(motoru durdur, dosyayi kapat)...", flush=True)
    time.sleep(1)
    print(f"[PID={os.getpid()}] duzgun kapandim.", flush=True)
    sys.exit(0)


signal.signal(signal.SIGINT, kapat)
signal.signal(signal.SIGTERM, kapat)
# signal.signal(signal.SIGKILL, kapat)  # hata verir: SIGKILL yakalanamaz

while True:
    print(f"[PID={os.getpid()}] calisiyorum...", flush=True)
    time.sleep(2)
