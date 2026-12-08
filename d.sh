#!/bin/bash
cd ~/rpfiscal && python3 deploy.py rp-fiscal-site 2>&1 | tail -2
D=~/ebe/v3/especialistablingerp; [ -f $D/deploy.py ] || cp ~/ebe/especialistablingerp/deploy.py $D/; cd $D && python3 deploy.py especialista-bling-erp 2>&1 | tail -2
D=~/be/blingespecialista; [ -f $D/deploy.py ] || cp ~/ebe/especialistablingerp/deploy.py $D/; cd $D && python3 deploy.py bling-especialista 2>&1 | tail -2
echo FIM_DEPLOY
