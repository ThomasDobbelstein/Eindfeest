import numpy as np
from eindfeest.ZenderController import ArduinoVISADevice
import time

# MORSE = {
#     "A": ".-",    "B": "-...",  "C": "-.-.",  "D": "-..",   "E": ".",
#     "F": "..-.",  "G": "--.",   "H": "....",  "I": "..",    "J": ".---",
#     "K": "-.-",   "L": ".-..",  "M": "--",    "N": "-.",    "O": "---",
#     "P": ".--.",  "Q": "--.-",  "R": ".-.",   "S": "...",   "T": "-",
#     "U": "..-",   "V": "...-",  "W": ".--",   "X": "-..-",  "Y": "-.--",
#     "Z": "--..",
#     "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
#     "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
#     ".": ".-.-.-", ",": "--..--", "?": "..--..", "!": "-.-.--",
#     "/": "-..-.",  "-": "-....-", "@": ".--.-.", "=": "-...-",}

class SendMorse:

    def __init__(self):

        self.device = ArduinoVISADevice("ASRL11::INSTR")

    def short_signal(self):

        time_short = time.time() + 1 
        while time.time() < time_short:
            self.device.set_output_value(1000)

    def long_signal(self):
        time_long = time.time() + 3
        while time.time() < time_long:
            self.device.set_output_value(1000)

    def Break(self):
        time_break = time.time() + 2
        while time.time() < time_break:
            self.device.set_output_value(1)

    def Uit(self):
        self.device.set_output_value(1)


doemaarja = SendMorse()
doemaarja.short_signal()
doemaarja.Break()
doemaarja.short_signal()
doemaarja.Break()
doemaarja.short_signal()
doemaarja.Break()
doemaarja.short_signal()
doemaarja.Uit()