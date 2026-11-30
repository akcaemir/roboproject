# MUH413 Hafta 03 — Süreçler Arası İletişim

Sadece Python 3 standart kütüphanesi kullanıldı (Linux / Ubuntu 26.04 + ROS 2 Lyrical).

## Hızlı başlatma (video için)
```bash
chmod +x calistir/*.sh
./calistir/0_video_basi.sh
./calistir/gorev2.sh
./calistir/gorev3.sh      # ~2 dk sürer, ps ve kill otomatik
./calistir/gorev4.sh      # ROS 2 Lyrical gerekir
```

## Video başı
```bash
date; hostname; whoami; lsb_release -ds
```

## Görev 2 — iki süreç, iki yöntem, üç veri türü
```bash
cd kaynak
python3 gorev2_boru.py                # boru (os.pipe + os.fork)
python3 gorev2_paylasimli_bellek.py   # paylaşımlı bellek + 2 semafor
```
Çıktıda GONDEREN ve ALICI farklı PID yazar. `ortak.py` bayta çevirme (struct) kodudur.

## Görev 3
```bash
python3 gorev3_is_parcacigi.py        # aynı işi thread ile yap: PID aynı, TID farklı

python3 gorev3_zombi_yetim.py zombi   # 2. terminalde: ps -o pid,ppid,stat,cmd -C python3  -> STAT 'Z' <defunct>
python3 gorev3_zombi_yetim.py yetim   # çocuğun PPID'si 1'e (ya da systemd --user) döner

python3 gorev3_sinyal.py              # 2. terminalde PID ile:
kill -s SIGINT  <PID>                 #   yakalanır, temizlik yapar
kill -s SIGTERM <PID>                 #   yakalanır, temizlik yapar
kill -s SIGKILL <PID>                 #   anında ölür, temizlik yok
```

## Görev 4 — ROS 2 Lyrical
```bash
# Terminal 1
source /opt/ros/lyrical/setup.bash
ros2 run demo_nodes_py talker
# Terminal 2
source /opt/ros/lyrical/setup.bash
ros2 run demo_nodes_py listener
# Terminal 3
ps -o pid,ppid,stat,cmd -C python3 | grep -E "talker|listener"
```
Paket yoksa: `sudo apt install ros-lyrical-demo-nodes-py`

## Rapor için notlar (kendi cümlelerinle yaz)
- **int → yapı farkı:** int sabit 4 bayt. Dizi/metin değişken boy, o yüzden önce uzunluk gönderiliyor (`<I`). Borunun mesaj sınırı yok, her mesaja `[tür|uzunluk]` başlığı eklendi; alıcı önce 5 bayt başlığı, sonra tam `uzunluk` bayt okur (`tam_oku`).
- **Farklı mimari/dil:** bayt sırası (endianness), tip boyu (`long` 4/8 bayt), C struct dolgusu (padding) farklı olabilir. Çözüm: biçimi açıkça tanımlamak = serileştirme. Kodda `<` ile little-endian sabitlendi. (Not: dizi `float` (4 bayt) gönderildiği için alıcıda 5.54 → 5.539999… görünür.)
- **Paylaşımlı bellekte yarım okuma:** okuyucu eski + yeni karışık veri görür. `bos`/`dolu` semaforlarıyla önlendi.
- **Thread ile:** bellek ortak, `queue.Queue` ile Python nesnesi doğrudan geçer, serileştirme yok, PID aynı. Bedeli: bir thread çökerse/belleği bozarsa hepsi etkilenir; kilit gerekir; Python'da GIL.
- **Zombi:** bitmiş ama ebeveyni `wait()` yapmamış çocuk (`Z`). Ebeveyn `wait()` deyince ya da ebeveyn ölünce temizlenir. **Yetim:** ebeveyni önce ölen, hâlâ çalışan çocuk; init/systemd evlat edinir.
- **Sinyaller:** SIGINT/SIGTERM yakalanabilir → robot motoru durdurup güvenli kapanabilir. SIGKILL yakalanamaz → motor son komutta kalabilir. `ros2 launch` önce SIGINT/SIGTERM gönderir, bu yüzden.
- **ROS 2 ne yapıyor:** mesaj tipi `.msg` ile tanımlı (biçim), rmw/DDS CDR ile serileştirir ve geri çözer, keşif (discovery) ile karşı düğümü bulur, taşımayı (UDP/paylaşımlı bellek) seçer. Biz sadece `publish()` / callback yazıyoruz.
