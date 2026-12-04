import time

from ontvanger_controller import ArduinoVISADevice_ontvanger


class MorseChecker:
    def __init__(self, port):
        self.device = ArduinoVISADevice_ontvanger(port)

    def check_morse_signal_once(self):
        """Checks the morse signal by reading the output value from the arduino device"""
        check_value = self.device.get_input_adc()
        timer = 0
        if check_value < 20:
            signal_is_too_low = True
            return signal_is_too_low
        else:
            for x in range(0, 300):
                timer+=1
                time_sleep = timer*0.01
                time.sleep(0.01)
                check_value = self.device.get_input_adc()
                if check_value<20:
                    stop_time = timer
                    return stop_time, True
                if True:
                    
                
        if stop_time <= 

        return
