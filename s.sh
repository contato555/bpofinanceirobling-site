#!/bin/bash
for d in ~/rpfiscal/public ~/ebe/v3/especialistablingerp/public ~/be/blingespecialista/public; do
  echo "=== $d  html=$(find $d -name '*.html' 2>/dev/null | wc -l)"
  ls $d/assets 2>/dev/null | tr '\n' ' ' | cut -c1-300; echo
  grep -rhoE '.{0,70}(Top Especialista|selo|Selo)[^<]{0,60}' $d --include=*.html 2>/dev/null | sort | uniq -c | sort -rn | head -8 | cut -c1-170
done
