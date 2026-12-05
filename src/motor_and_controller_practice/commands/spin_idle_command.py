import commands2

from subsystems.motor_subsystem import MotorSubsystem


class SpinIdleCommand(commands2.Command):
    """
    what does the motor do with no input? :)
    """

    def  __init__(self, spinmotor: MotorSubsystem):
        super().__init__()

        self.spinmotor = spinmotor
        self.addRequirements(spinmotor)

        
    def execute(self):
        self.spinmotor.motor_stop


    def isFinished(self) -> bool:
        return False