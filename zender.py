import pyvisa
import numpy as np
import time

a = [0, 1]
b = [1, 0, 0, 0]
c = [1, 0, 1, 0]

def list_resources():  
    rm = pyvisa.ResourceManager("@py")
    ports = rm.list_resources()
    print(ports)    

list_resources()

class ArduinoVISADevice:

    def __init__(self, port):
       
        rm = pyvisa.ResourceManager("@py")
        self.device = rm.open_resource(port, read_termination="\r\n", write_termination="\n")

    def set_output_value(self, value):

        self.device.query(f"OUT:CH0 {value}")

device = ArduinoVISADevice("ASRL11::INSTR")

time_short = time.time() + 1 

while time.time() < time_short:

    device.set_output_value(1000)

device.set_output_value(1)

time.sleep(2)

time_long = time.time() + 3

while time.time() < time_long:

    device.set_output_value(1000)

device.set_output_value(1)






