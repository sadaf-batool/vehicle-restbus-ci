BMS_STATUS_ID = 0x100 # BMS status sent by BMS and received by VCU
MOTOR_STATUS_ID = 0x200 # Motor status sent by Motor ECU and received by VCU
VCU_COMMAND_ID = 0x300 # VCU command sent by VCU and received by Motor ECU

from dataclasses import dataclass

@dataclass
class CANMessage:
    can_id: int
    data: dict