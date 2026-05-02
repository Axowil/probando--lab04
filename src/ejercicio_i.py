import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from chessPictures import *
from interpreter import draw

# --- Casillas base ---
light = square.negative()
dark  = square

def make_row(pattern, pieces):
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

# Piezas negras
pawnB   = pawn.negative()
rookB   = rock.negative()
knightB = knight.negative()
bishopB = bishop.negative()
queenB  = queen.negative()
kingB   = king.negative()

N = None

# --- Posicion APERTURA ESCOCESA tras 1.e4 e5 2.Cf3 Cc6 3.d4 ---
board = {
    8: [rookB,   N,      bishopB, queenB, kingB,  bishopB, knightB, rookB  ],
    7: [pawnB,   pawnB,  pawnB,   pawnB,  N,      pawnB,   pawnB,   pawnB  ],
    6: [N,       N,      knightB, N,      N,      N,       N,       N      ],
    5: [N,       N,      N,       N,      pawnB,  N,       N,       N      ],
    4: [N,       N,      N,       pawn,   pawn,   N,       N,       N      ],  # d4 y e4
    3: [N,       N,      N,       N,      N,      knight,  N,       N      ],
    2: [pawn,    pawn,   pawn,    N,      N,      pawn,    pawn,    pawn   ],  # d2 y e2 vacíos
    1: [rock,    knight, bishop,  queen,  king,   bishop,  N,       rock   ],
}

# Construir tablero
rows = []
for fila in [8, 7, 6, 5, 4, 3, 2, 1]:
    rows.append(make_row(patterns[fila], board[fila]))

tablero = rows[0]
for r in rows[1:]:
    tablero = Picture(tablero.img + r.img)

print("Apertura Escocesa: 1.e4 e5 2.Cf3 Cc6 3.d4")
draw(tablero)
