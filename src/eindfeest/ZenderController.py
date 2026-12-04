import pyvisa
import numpy as np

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




