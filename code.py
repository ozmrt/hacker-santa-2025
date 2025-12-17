import time, board
from audiocore import WaveFile
import touchio

try:
    from audioio import AudioOut
except ImportError:
    from audiopwmio import PWMAudioOut as AudioOut

audio = AudioOut(board.A0)

import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS

kbd = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(kbd)

pads = [
touchio.TouchIn(board.A1),
touchio.TouchIn(board.A2),
touchio.TouchIn(board.A3),
touchio.TouchIn(board.A4),
touchio.TouchIn(board.A5)
]

def play_audio(filename):
    with open(filename, "rb") as f:
        wave = WaveFile(f)
        audio.play(wave)
        while audio.playing:
            time.sleep(0.01)

while True:
    for index,pad in enumerate(pads):
        if pad.value and index==1: # capacitive pad A2
            # Example: Spotlight on macOS (Cmd+Space), type, Enter
            kbd.send(Keycode.GUI, Keycode.SPACE)
            time.sleep(0.1)
            layout.write("calculator.app")
            time.sleep(0.1)
            kbd.send(Keycode.ENTER)

            play_audio("para.wav")

        elif pad.value and index==2: # capacitive pad A3
            # e.g load persistent mac shortcut + bypass, from file ;)
            play_audio("laugh.wav")
            
        elif pad.value and index==3: # capacitive pad A4
            # do something else
            play_audio("rimshot.wav")
            
        else:
            pass
    

    time.sleep(0.02)
