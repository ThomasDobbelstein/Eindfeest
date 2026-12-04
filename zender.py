import pyvisa

def list_resources():
    """List available ports on computer

    Returns:
        tuple:available ports on computer
    """    
    rm = pyvisa.ResourceManager("@py")
    ports = rm.list_resources()
    return ports    

class ArduinoVISADevice:
    """ Class which communicates with arduino

    Within this class there are possibilities to set the output channel on a certain voltage, 
    by calculating the corresponding ADC value. Furthermore there is the possibility to get the input 
    value of a channel of choice
    """       
    def __init__(self, port):
        """Initialising method;
        makes connection to arduino, makes signal readable

        Args:
            port (int): port which Arduino is connected to
        """        
        rm = pyvisa.ResourceManager("@py")
        self.device = rm.open_resource(port, read_termination="\r\n", write_termination="\n"
        )

    def set_output_value(self, value):
        """Set output in ADC value on channnel 0

        Args:
            value (int): ADC value
        """        
        self.device.query(f"OUT:CH0 {value}")

list_resources()
