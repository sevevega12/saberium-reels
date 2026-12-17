#!/bin/bash
# Render bueno: la bombilla en sus seis estados de luz, el plano del cartel y el viaje por la carretera. Se puede cortar y reanudar.
cd "$(dirname "$0")"
python3 bombilla.py 1.2 16 ../work/bo silueta,off,l1,l2,l3,todo,fil && python3 capas.py ../work/bo
python3 carretera.py luces 100 10 ../work/ca
python3 carretera.py rango 64 6 ../work/fr 135 283 && echo FIN
