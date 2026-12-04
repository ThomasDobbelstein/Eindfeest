from ontvanger_check_once import dot_or_dash
import time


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


class making_sentences:
    def __init__(self, port):
        self.letter_maker = making_letters(port)

    def make_word(self, max_letters=6, pause_between_letters=1.0):
        letters = []

        for _ in range(max_letters):
            letter = self.letter_maker.make_letter()

            if letter == "?":
                # Geen geldige letter gevonden: als we al letters hebben, stopt het woord
                if letters:
                    break
                time.sleep(0.1)
                continue

            letters.append(letter)
            time.sleep(pause_between_letters)

        word = "".join(letters)
        print("Woord:", word)
        return word

    def make_sentence(self, max_words=5, pause_between_words=2.0):
        words = []

        for _ in range(max_words):
            word = self.make_word()

            if not word:
                if words:
                    break
                time.sleep(0.1)
                continue

            words.append(word)
            time.sleep(pause_between_words)

        sentence = " ".join(words)
        print("Zin:", sentence)
        return sentence


if __name__ == "__main__":
    PORT = "ASRL/dev/cu.usbmodem1101::INSTR"
    sentence_maker = making_sentences(PORT)
    time.sleep(2)
    sentence_maker.make_sentence()
