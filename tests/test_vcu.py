import unittest

from can.bus import CANBus
from ecu.bms import BMS
from ecu.motor import MotorECU
from ecu.vcu import VCU

class TestVCU(unittest.TestCase):

    def test_vcu_receives_bms_and_motor_status(self):
        bus = CANBus()
        bms = BMS()
        motor = MotorECU()
        vcu = VCU()

        bms.send_status(bus)
        motor.send_status(bus)

        while True:
            message = bus.receive()

            if message is None:
                break

            vcu.receive_message(message)

        self.assertEqual(vcu.battery_soc, 100.0)
        self.assertEqual(vcu.motor_speed, 0.0)

    def test_vcu_detects_wrong_soc(self):
        bus = CANBus()
        bms = BMS()
        vcu = VCU()
        bms.soc = 50.0
        bms.send_status(bus) 

        message = bus.receive()
        vcu.receive_message(message) 

        self.assertEqual(vcu.battery_soc, 50.0) 

    def test_vcu_enable(self):
        vcu = VCU()

        self.assertFalse(vcu.enabled)

        vcu.enable()

        self.assertTrue(vcu.enabled)
             
if __name__ == "__main__":
    unittest.main()