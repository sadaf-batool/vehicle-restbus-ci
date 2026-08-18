from can.bus import CANBus
from ecu.vcu import VCU
from ecu.bms import BMS
from ecu.motor import MotorECU

bus = CANBus()
bms = BMS()
vcu = VCU()

vcu.enable()
motor = MotorECU()
bms.send_status(bus)
motor.send_status(bus)

vcu.send_command(bus, torque=50.0)

while True:
           message =bus.receive()
           if message is None:
               break
           vcu.receive_message(message)
           motor.receive_message(message)

#if message:
#    vcu.receive_message(message)
#message = bus.receive()

#if message:
#    vcu.receive_message(message)
print(vcu.status())

