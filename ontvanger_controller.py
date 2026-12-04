import pyvisa


def list_resources():
    """List available ports on computer

    Returns:
        tuple:available ports on computer
    """
    rm = pyvisa.ResourceManager("@py")
    ports = rm.list_resources()
    return ports


class ArduinoVISADevice_ontvanger:
    """Class which communicates with arduino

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
        self.device = rm.open_resource(
            port, read_termination="\r\n", write_termination="\n"
        )
        self.device.query("OUT:CH0 1000")

    def get_input_adc(self):
        """gets output value from arduino"""
        return int(self.device.query("MEAS:CH2?"))
