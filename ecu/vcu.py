from can.message import CANMessage
from can.messages import BMS_STATUS_ID, MOTOR_STATUS_ID, VCU_COMMAND_ID

class VCU:
    def __init__(self):
        self.enabled = False
        self.battery_soc = None
        self.motor_speed = None

    def enable(self):
        self.enabled = True

    def receive_message(self, message):
        if message.can_id == BMS_STATUS_ID:
            self.battery_soc = message.data["soc"]

        elif message.can_id == MOTOR_STATUS_ID:
            self.motor_speed = message.data["speed"]
       
    def update_motor_speed(self, speed):
        self.motor_speed = speed

    def status(self):
        return{
            "enabled": self.enabled,
            "battery_soc": self.battery_soc,
            "motor_speed": self.motor_speed,
        }                
    def send_command(self, bus, torque):
        message = CANMessage(
            can_id = VCU_COMMAND_ID,
            data={"torque": torque}
        )
        bus.send(message)        