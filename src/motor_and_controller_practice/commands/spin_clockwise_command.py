import commands2
from subsystems.motor_subsystem import MotorSubsystem



class SpinClockwiseCommand(commands2.Command):
    """
    This command tells the motor to spin clockwise
    """

    def __init__(self, spin: MotorSubsystem):
        super().__init__()

        self.spin = spin
        self.addRequirements(spin)


    def execute(self):

        self.spin.motor_action(-0.3)