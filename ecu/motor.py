from can.message import CANMessage
from can.messages import MOTOR_STATUS_ID
from can.messages import VCU_COMMAND_ID

class MotorECU:
    def __init__(self):
        self.speed = 0.0

    def send_status(self, bus):
        message = CANMessage(
        can_id = MOTOR_STATUS_ID,
        data = {"speed": self.speed}
        )
        bus.send(message)
        return self.speed   
    def receive_message(self, message):
        if message.can_id == VCU_COMMAND_ID:
            torque = message.data["torque"] 
            print(f"Motor received torque command: {torque}%")
            