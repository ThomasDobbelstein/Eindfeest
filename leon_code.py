import pyvisa
import time

rm = pyvisa.ResourceManager("@py")
ports = rm.list_resources()
print(ports)

device = rm.open_resource(
    "ASRL3::INSTR", read_termination="\r\n", write_termination="\n"
)
import time

# device = ...  # <- jouw bestaande setup hier laten staan

AAN = "OUT:CH0 828"
UIT = "OUT:CH0 0"
T = 0.05  # lengte van één punt (s); streep = 3T, pauzes volgens standaard morse

MORSE = {
    "A": ".-",
    "B": "-...",
    "C": "-.-.",
    "D": "-..",
    "E": ".",
    "F": "..-.",
    "G": "--.",
    "H": "....",
    "I": "..",
    "J": ".---",
    "K": "-.-",
    "L": ".-..",
    "M": "--",
    "N": "-.",
    "O": "---",
    "P": ".--.",
    "Q": "--.-",
    "R": ".-.",
    "S": "...",
    "T": "-",
    "U": "..-",
    "V": "...-",
    "W": ".--",
    "X": "-..-",
    "Y": "-.--",
    "Z": "--..",
    "0": "-----",
    "1": ".----",
    "2": "..---",
    "3": "...--",
    "4": "....-",
    "5": ".....",
    "6": "-....",
    "7": "--...",
    "8": "---..",
    "9": "----.",
    ".": ".-.-.-",
    ",": "--..--",
    "?": "..--..",
    "!": "-.-.--",
    "/": "-..-.",
    "-": "-....-",
    "@": ".--.-.",
    "=": "-...-",
}


def toon(duur):
    device.query(AAN)
    time.sleep(duur)
    device.query(UIT)


def zend(tekst):
    for w, woord in enumerate(tekst.upper().split()):
        if w:
            time.sleep(7 * T)  # pauze tussen woorden
        eerste = True
        for letter in woord:
            code = MORSE.get(letter)
            if code is None:
                continue  # onbekend teken overslaan
            if not eerste:
                time.sleep(3 * T)  # pauze tussen letters
            eerste = False
            print(letter, code)
            for i, teken in enumerate(code):
                if i:
                    time.sleep(T)  # pauze binnen een letter
                toon(T if teken == "." else 3 * T)


if _name_ == "_main_":
    while True:
        tekst = input("Tekst: ")
        zend(tekst)
        print("done")
