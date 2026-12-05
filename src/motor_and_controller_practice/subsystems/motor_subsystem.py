import commands2
import rev
import wpilib 

from constants.motorconstants import MotorConstants

from constants.newtypes import percentage




class MotorSubsystem(commands2.Subsystem):
    def __init__(self):
        super().__init__()

        self.spin_motor = rev.SparkFlex(MotorConstants.MOTOR_ID, rev.SparkFlex.MotorType.kBrushless)


    def motor_action(self, speed: percentage):
        self.spin_motor.set(speed)


    def motor_stop(self):
        self.spin_motor.stopMotor()


    