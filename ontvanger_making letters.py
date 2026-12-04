from ontvanger_check_once import dot_or_dash, time


MORSE_DICT = {
    ".-": "A",
    "-...": "B",
    "-.-.": "C",
    "-..": "D",
    ".": "E",
    "..-.": "F",
    "--.": "G",
    "....": "H",
    "..": "I",
    ".---": "J",
    "-.-": "K",
    ".-..": "L",
    "--": "M",
    "-.": "N",
    "---": "O",
    ".--.": "P",
    "--.-": "Q",
    ".-.": "R",
    "...": "S",
    "-": "T",
    "..-": "U",
    "...-": "V",
    ".--": "W",
    "-..-": "X",
    "-.--": "Y",
    "--..": "Z",
}


class making_letters:
    def __init__(self, port):
        self.check_once = dot_or_dash(port)

    def make_letter(self, max_pulses=5, pause_between_pulses=0.5):
        symbols = []

        for _ in range(max_pulses):
            stop_time = self.check_once.check_morse_signal()

            if stop_time is None:
                # Geen signaal gezien: als er al dots/dashes zijn, is de letter klaar
                if symbols:
                    break
                time.sleep(0.05)
                continue

            if stop_time <= 100:
                symbols.append(".")
            else:
                symbols.append("-")

            time.sleep(pause_between_pulses)

        code = "".join(symbols)
        letter = MORSE_DICT.get(code, "?")
        print(code, "->", letter)
        return letter
