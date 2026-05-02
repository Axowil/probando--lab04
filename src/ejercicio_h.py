"""
Ejercicio H - Apertura Italiana
Movimientos: 1.e4 e5  2.Cf3 Cc6  3.Ac4

Posicion inicial del tablero:
  8: T  C  A  D  R  A  C  T   (negras)
  7: P  P  P  P  P  P  P  P
  6: .  .  .  .  .  .  .  .
  5: .  .  .  .  .  .  .  .
  4: .  .  .  .  .  .  .  .
  3: .  .  .  .  .  .  .  .
  2: P  P  P  P  P  P  P  P
  1: T  C  A  D  R  A  C  T   (blancas)
     a  b  c  d  e  f  g  h

Tras los movimientos:
  1.e4  -> peon blanco e2 -> e4
  1...e5 -> peon negro e7 -> e5
  2.Cf3 -> caballo blanco g1 -> f3
  2...Cc6 -> caballo negro b8 -> c6
  3.Ac4  -> alfil blanco f1 -> c4
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from chessPictures import *
from interpreter import draw

# --- Casillas base ---
# Casilla clara (gris claro)
light = square.negative()   # '_' -> '=' invertido = casilla clara
dark  = square              # casilla oscura original

def make_row(pattern, pieces):
    """
    Construye una fila del tablero.
    pattern: lista de 8 colores de casilla ('L'=clara, 'D'=oscura)
    pieces:  lista de 8 Picture (o None para casilla vacía)
    """
    cells = []
    for i in range(8):
        base = light if pattern[i] == 'L' else dark
        if pieces[i] is not None:
            cell = base.under(pieces[i])
        else:
            cell = base
        cells.append(cell)

    row_pic = cells[0]
    for c in cells[1:]:
        row_pic = row_pic.join(c)
    return row_pic

# Patrones de color por fila (fila 8 arriba, fila 1 abajo)
# a=0 b=1 c=2 d=3 e=4 f=5 g=6 h=7
# fila 8: a=oscuro, b=claro, ...
D, L = 'D', 'L'

patterns = {
    8: [D,L,D,L,D,L,D,L],
    7: [L,D,L,D,L,D,L,D],
    6: [D,L,D,L,D,L,D,L],
    5: [L,D,L,D,L,D,L,D],
    4: [D,L,D,L,D,L,D,L],
    3: [L,D,L,D,L,D,L,D],
    2: [D,L,D,L,D,L,D,L],
    1: [L,D,L,D,L,D,L,D],
}

# Piezas negras (negativo de las blancas)
pawnB   = pawn.negative()
rookB   = rock.negative()
knightB = knight.negative()
bishopB = bishop.negative()
queenB  = queen.negative()
kingB   = king.negative()

# None = casilla vacía
N = None

# --- Posicion APERTURA ITALIANA tras 1.e4 e5 2.Cf3 Cc6 3.Ac4 ---
#
# Fila 8 (negras): T . A D R A . T   (Cc6 -> b8 ahora vacío, c6 tiene caballo)
# Fila 7 (negras): P P P P . P P P   (e7 vacío)
# Fila 6 (negras): . . C . . . . .   (Cc6)
# Fila 5 (negras): . . . . P . . .   (e5)
# Fila 4 (blancas): . . A . P . . .  (Ac4, e4)
# Fila 3 (blancas): . . . . . C . .  (Cf3)
# Fila 2 (blancas): P P P P . P P P  (e2 vacío)
# Fila 1 (blancas): T C A D R . . T  (f1 vacío, g1 vacío)

board = {
    8: [rookB,   N,      bishopB, queenB, kingB,  bishopB, knightB, rookB  ],
    7: [pawnB,   pawnB,  pawnB,   pawnB,  N,      pawnB,   pawnB,   pawnB  ],
    6: [N,       N,      knightB, N,      N,      N,       N,       N      ],
    5: [N,       N,      N,       N,      pawnB,  N,       N,       N      ],
    4: [N,       N,      bishop,  N,      pawn,   N,       N,       N      ],
    3: [N,       N,      N,       N,      N,      knight,  N,       N      ],
    2: [pawn,    pawn,   pawn,    pawn,   N,      pawn,    pawn,    pawn   ],
    1: [rock,    knight, bishop,  queen,  king,   N,       N,       rock   ],
}

# Construir tablero completo de arriba hacia abajo
rows = []
for fila in [8, 7, 6, 5, 4, 3, 2, 1]:
    rows.append(make_row(patterns[fila], board[fila]))

tablero = rows[0]
for r in rows[1:]:
    tablero = Picture(tablero.img + r.img)

print("Apertura Italiana: 1.e4 e5 2.Cf3 Cc6 3.Ac4")
draw(tablero)
