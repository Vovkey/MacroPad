import board
from kmk.kmk_keyboard import KMKKeyboard    
from kmk.keys import KC
from kmk.scanners.keypad import KeysScanner
from kmk.extensions.media_keys import MediaKeys


keyboard = KMKKeyboard()

keyboard.extensions.append(MediaKeys())

keyboard.matrix = KeysScanner(
    pins=[board.D10, board.D9, board.D8, board.D7, board.D5, board.D6],
    value_when_pressed=False,
)

keyboard.keymap = [
    [
        KC.F13,
        KC.MNXT,
        KC.MPLY,
        KC.MPRV,
        KC.VOLU,
        KC.VOLD
    ]
]

if __name__ == "__main__":
    keyboard.go()