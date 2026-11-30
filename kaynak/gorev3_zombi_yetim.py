"""Gorev 3: zombi ve yetim surec.

  python3 gorev3_zombi_yetim.py zombi  -> cocuk biter, ebeveyn 30 sn beklemez (wait yok)
  python3 gorev3_zombi_yetim.py yetim  -> ebeveyn hemen biter, cocuk 30 sn yasar

Bu sirada baska terminalde:
  ps -o pid,ppid,stat,cmd -p <PID'ler>   (ya da: ps -o pid,ppid,stat,cmd -C python3)
"""
import os
import sys
import time

mod = sys.argv[1] if len(sys.argv) > 1 else "zombi"
pid = os.fork()

if mod == "zombi":
    if pid == 0:
        print(f"[COCUK PID={os.getpid()}] bitiyorum")
        os._exit(0)
    print(f"[EBEVEYN PID={os.getpid()}] cocuk={pid}. 30 sn wait() cagirmiyorum -> cocuk 'Z' durumunda")
    time.sleep(30)
    os.waitpid(pid, 0)  # zombi burada temizlenir
    print(f"[EBEVEYN] wait() cagirdim, zombi gitti. 15 sn daha bekliyorum, ps ile kontrol et")
    time.sleep(15)
else:  # yetim
    if pid == 0:
        for _ in range(6):
            print(f"[COCUK PID={os.getpid()}] ebeveynim (PPID) = {os.getppid()}")
            time.sleep(5)
        os._exit(0)
    print(f"[EBEVEYN PID={os.getpid()}] cocuk={pid}. Hemen bitiyorum -> cocuk yetim kalir")
    time.sleep(1)
