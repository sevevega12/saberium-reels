#!/bin/bash
# Render bueno de la escena 3D: 804 fotogramas seguidos y el cierre (cámara quieta) de 6 en 6. Se puede cortar y reanudar.
cd "$(dirname "$0")"
python3 escena.py rango 1.0 6 ../work/fr 0 804 && python3 escena.py rango 1.0 6 ../work/fr 804 985 6 && echo FIN
