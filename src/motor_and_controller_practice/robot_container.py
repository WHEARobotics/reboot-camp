import commands2
import commands2.cmd
from commands2.button import CommandXboxController


from commands.spin_clockwise_command import SpinClockwiseCommand
from commands.spin_counterclockwise_command import SpinCounterClockwiseCommand
from commands.spin_idle_command import SpinIdleCommand

from subsystems.motor_subsystem import MotorSubsystem

from constants.motorconstants import MotorConstants
from constants.operatorinterfaceconstants import OperatorInterfaceConstants





class RobotContainer:
    def __init__(self):

        self.motor_subsystem = MotorSubsystem()

        self.dr_controller = self._initialize_dr_controller() 

        self._initialize_default_commands()


    def _initialize_default_commands(self):
        self.motor_subsystem.setDefaultCommand(
            SpinIdleCommand(self.motor_subsystem)
        )




    def _initialize_dr_controller(self):
        controller = CommandXboxController(
            OperatorInterfaceConstants.DRIVER_CONTROLLER_PORT
        )

        controller.rightTrigger().whileTrue(
            SpinClockwiseCommand(spin = self.motor_subsystem)
        )

        controller.leftTrigger().whileTrue(
            SpinCounterClockwiseCommand(spin = self.motor_subsystem)
        )


        return controller