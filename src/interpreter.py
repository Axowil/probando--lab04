import pygame, sys
from pygame.locals import *
from colors import *

def parseLine(DISPLAY, y, s):
  x = 0
  for c in s:
    pygame.draw.line(DISPLAY, color[c], (x, y), (x, y))
    x += 1

def draw(picture):
  try:
    img = picture.img
  except:
    img = picture
    
  pygame.init()

  n = len(img)
  ancho = len(img[0]) if n > 0 else 0

  DISPLAY = pygame.display.set_mode((ancho, n))
  DISPLAY.fill(WHITE) 

  for i in range(0, n):
    parseLine(DISPLAY, i, img[i])

  # --- EL BUCLE DE CONTROL ---
  while True:
    for event in pygame.event.get():
      # Cuando se de el click
      if event.type == QUIT:
        pygame.quit()
        sys.exit() # Necesitas el import sys que ya tienes arriba
      
    # Actualiza el contenido de la pantalla
    pygame.display.update()