from can.message import CANMessage
from can.message import BMS_STATUS_ID

class BMS:
    def __init__(self):
        self.soc =100.0

    def send_status(self, bus):
        message = CANMessage(
            can_id = BMS_STATUS_ID,
            data = {"soc": self.soc}
        )
        bus.send(message)
        

    
    