#!/bin/bash
# Gorev 2: boru ve paylasimli bellek
cd "$(dirname "$0")/../kaynak"
echo "===== BORU ====="
python3 gorev2_boru.py
echo
echo "===== PAYLASIMLI BELLEK ====="
python3 gorev2_paylasimli_bellek.py
