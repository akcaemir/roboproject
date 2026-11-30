#!/bin/bash
# Gorev 3: thread, zombi, yetim, sinyaller
cd "$(dirname "$0")/../kaynak"
PS="ps -o pid,ppid,stat,cmd"

echo "===== THREAD (PID ayni, TID farkli) ====="
python3 gorev3_is_parcacigi.py

echo; echo "===== ZOMBI ====="
python3 gorev3_zombi_yetim.py zombi &
sleep 2
echo "--- ps (cocuk Z <defunct> olmali):"
$PS --ppid $!
$PS -p $!
echo "--- ebeveyn wait() yapana kadar bekleniyor (~30 sn)..."
sleep 30
echo "--- ps (zombi gitmis olmali):"
$PS --ppid $!
wait

echo; echo "===== YETIM ====="
python3 gorev3_zombi_yetim.py yetim
sleep 3
echo "--- ps (cocugun PPID'si artik 1 ya da systemd):"
$PS -C python3 | grep -E "PID|yetim"
sleep 30   # cocuk kendi bitsin

echo; echo "===== SINYALLER ====="
for SIG in SIGINT SIGTERM SIGKILL; do
    echo "--- $SIG gonderiliyor"
    python3 gorev3_sinyal.py &
    P=$!
    sleep 3
    kill -s $SIG $P
    wait $P
    echo "--- cikis kodu: $? ($SIG)"
    echo
done
