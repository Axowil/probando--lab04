# LAB04 - Tablero de Ajedrez con Picture
 
## Requisitos
 
- Python 3.x
- pygame
## Instalación con venv
 
```bash
# 1. Crear entorno virtual
python -m venv venv
 
# 2. Activar entorno virtual
# En Linux/Mac:
source venv/bin/activate
# En Windows:
venv\Scripts\activate
 
# 3. Instalar dependencias
pip install -r requirements.txt
```
 
## Ejecución
 
```bash
# Ejercicio H - Apertura Italiana (1.e4 e5 2.Cf3 Cc6 3.Ac4)
python src/ejercicio_h.py
 
# Ejercicio I - Apertura Escocesa (1.e4 e5 2.Cf3 Cc6 3.d4)
python src/ejercicio_i.py
```
 
## Descripción de los ejercicios
 
### Ejercicio H — Apertura Italiana
`1.e4 e5 2.Cf3 Cc6 3.Ac4`
 
Las blancas desarrollan su alfil a c4 para presionar el peón de f7
y controlar el centro, creando amenazas en el flanco de rey.
 
### Ejercicio I — Apertura Escocesa
`1.e4 e5 2.Cf3 Cc6 3.d4`
 
Las blancas buscan abrir el centro con 3.d4, desafiando el control
de las negras y permitiendo un juego rápido y directo.
 
## Estructura del proyecto
 
```
LAB04-DAW/
├── requirements.txt
├── README.md
└── src/
    ├── pictures/          # Imágenes PNG de las piezas
    ├── colors.py          # Colores y mapa de caracteres
    ├── pieces.py          # Representación ASCII de las piezas
    ├── picture.py         # Clase Picture con todos los métodos
    ├── chessPictures.py   # Objetos Picture de cada pieza
    ├── interpreter.py     # Función draw() con pygame
    ├── ejercicio_h.py     # Apertura Italiana
    └── ejercicio_i.py     # Apertura Escocesa
```