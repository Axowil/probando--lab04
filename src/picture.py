from colors import *

class Picture:
  def __init__(self, img):
    self.img = img

  def __eq__(self, other):
    return self.img == other.img

  def _invColor(self, color):
    if color not in inverter:
      return color
    return inverter[color]

  def verticalMirror(self):
    """Devuelve el espejo vertical de la imagen"""
    return Picture([row[::-1] for row in self.img])

  def horizontalMirror(self):
    """Devuelve el espejo horizontal de la imagen"""
    return Picture(self.img[::-1])

  def negative(self):
    """Devuelve un negativo de la imagen"""
    result = []
    for row in self.img:
      new_row = ''
      for c in row:
        new_row += self._invColor(c)
      result.append(new_row)
    return Picture(result)

  def join(self, p):
    """Devuelve una nueva figura poniendo p al lado derecho"""
    result = []
    for i in range(len(self.img)):
      result.append(self.img[i] + p.img[i])
    return Picture(result)

  def up(self, p):
    """Devuelve una nueva figura poniendo p encima de la figura actual"""
    return Picture(p.img + self.img)

  def under(self, p):
    """Devuelve una nueva figura poniendo p sobre la figura actual"""
    result = []
    for i in range(len(self.img)):
      new_row = ''
      for j in range(len(self.img[i])):
        pc = p.img[i][j] if j < len(p.img[i]) else ' '
        sc = self.img[i][j] if j < len(self.img[i]) else ' '
        new_row += sc if pc == ' ' else pc
      result.append(new_row)
    return Picture(result)

  def horizontalRepeat(self, n):
    """Repite la figura actual al costado n veces"""
    result = self
    for _ in range(n - 1):
      result = result.join(self)
    return result

  def verticalRepeat(self, n):
    """Repite la figura actual debajo n veces"""
    result = self
    for _ in range(n - 1):
      result = Picture(result.img + self.img)
    return result

  def rotate(self):
    """Rota la figura 90 grados en sentido horario"""
    rows = len(self.img)
    cols = len(self.img[0]) if rows > 0 else 0
    result = []
    for c in range(cols):
      new_row = ''
      for r in range(rows - 1, -1, -1):
        new_row += self.img[r][c] if c < len(self.img[r]) else ' '
      result.append(new_row)
    return Picture(result)