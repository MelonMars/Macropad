import board
from kmk.kmk_keyboard import KMKKeyboard as _KMKKeyboard
from kmk.scanners import DiodeOrientation

class KMKKeyboard(_KMKKeyboard):
    row_pins = (board.D0, board.D1)
    
    col_pins = (board.D2, board.D3, board.D6)
    
    diode_orientation = DiodeOrientation.COL2ROW
