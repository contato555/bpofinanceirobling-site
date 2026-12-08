#!/bin/bash
cd ~/rpfiscal/public; grep -n -A14 '<footer' index.html | cut -c1-150; grep -c footer-seal style.css; grep -o '\.footer-seal[^}]*}' style.css ~/be/blingespecialista/public/assets/style.css ~/ebe/v3/especialistablingerp/public/assets/style.css; grep -o '\.seal-row[^}]*}' ~/be/blingespecialista/public/assets/style.css | head -3
