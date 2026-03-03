import board
from kmk.kmk_keyboard import KMKKeyboard as _KMKKeyboard
from kmk.scanners import DiodeOrientation
from kmk.keys import KC
from kmk.modules.layers import Layers
from kmk.modules.encoder import EncoderHandler
from kmk.extensions.peg_oled import Oled, OledDisplayMode, OledReactionType


class KMKKeyboard(_KMKKeyboard):
    row_pins = (board.D0, board.D1)
    col_pins = (board.D2, board.D3, board.D6)
    diode_orientation = DiodeOrientation.COL2ROW


keyboard = KMKKeyboard()

layers = Layers()
encoder_handler = EncoderHandler()
keyboard.modules = [layers, encoder_handler]

encoder_handler.pins = (
    (board.D8, board.D7, None, False),
)

oled_ext = Oled(
    OledDisplayMode.TXT,
    device_address=0x3C,
    i2c_device=keyboard.i2c_init(scl=board.D5, sda=board.D4)
)
keyboard.extensions.append(oled_ext)

keyboard.keymap = [
    [
        KC.A,    KC.B,    KC.MUTE,
        KC.C,    KC.D,    KC.PLAY,
    ]
]

encoder_handler.map = [
    ((KC.VOLU, KC.VOLD),),
]

if __name__ == '__main__':
    keyboard.go()
