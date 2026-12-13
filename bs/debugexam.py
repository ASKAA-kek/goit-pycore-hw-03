class RobotController:
    """Control a robot's position and power level.

    The robot has:
        x-coordinate
        y-coordinate
        power level

    Moving by one coordinate unit consumes one power unit.
    The power level cannot exceed 100.
    """

    def __init__(self, x=0, y=0, power=100):
        self.x = x
        self.y = y
        self.power = power

        self.commands = {
            "right": self._right,
            "up": self._up,
            "charge": self._charge,
            "move": self._move,
        }

    def _check_power(self, required_power):
        """Check whether the robot has enough power."""

        if self.power < required_power:
            raise ValueError(
                "The robot does not have enough power"
            )

    def _right(self, distance, *args):
        """Move the robot to the right.

        A positive distance moves the robot right.
        A negative distance moves the robot left.
        """

        if args:
            raise TypeError(
                f"right takes exactly 1 argument "
                f"({len(args) + 1} given)"
            )

        distance = int(distance)
        required_power = abs(distance)

        self._check_power(required_power)

        self.x += distance
        self.power -= required_power

    def _up(self, distance, *args):
        """Move the robot up.

        A positive distance moves the robot up.
        A negative distance moves the robot down.
        """

        if args:
            raise TypeError(
                f"up takes exactly 1 argument "
                f"({len(args) + 1} given)"
            )

        distance = int(distance)
        required_power = abs(distance)

        self._check_power(required_power)

        self.y += distance
        self.power -= required_power

    def _move(self, x_distance, y_distance, *args):
        """Move the robot along both x and y axes."""

        if args:
            raise TypeError(
                f"move takes exactly 2 arguments "
                f"({len(args) + 2} given)"
            )

        x_distance = int(x_distance)
        y_distance = int(y_distance)
        required_power = abs(x_distance) + abs(y_distance)

        self._check_power(required_power)

        self.x += x_distance
        self.y += y_distance
        self.power -= required_power

    def _charge(self, amount, *args):
        """Increase the robot's power level.

        The power level cannot exceed 100.
        """

        if args:
            raise TypeError(
                f"charge takes exactly 1 argument "
                f"({len(args) + 1} given)"
            )

        amount = int(amount)

        if amount < 0:
            raise ValueError(
                "Charge amount cannot be negative"
            )

        self.power = min(100, self.power + amount)

    def execute(self, code):
        """Parse and execute a robot command."""

        for command in self.commands:
            if (
                not code.startswith(command + "(")
                or not code.endswith(")")
            ):
                continue

            arguments = self._get_args(
                code[len(command) + 1:-1]
            )

            command_function = self.commands[command]

            if command_function is None:
                raise NotImplementedError(
                    f"The '{command}' command is not implemented"
                )

            command_function(*arguments)
            return

        raise ValueError(
            f"Unknown command: {code}"
        )

    def _get_args(self, code):
        """Extract command arguments separated by commas."""

        if not code.strip():
            return []

        return [
            argument.strip()
            for argument in code.split(",")
        ]

    def get_status(self):
        """Return the current robot status."""

        return {
            "x": self.x,
            "y": self.y,
            "power": self.power
        }


# Tests

robot = RobotController()

robot.execute("right(10)")

assert robot.x == 10
assert robot.y == 0
assert robot.power == 90

robot = RobotController()

robot.execute("up(5)")

assert robot.x == 0
assert robot.y == 5
assert robot.power == 95

robot = RobotController(power=70)

robot.execute("charge(20)")

assert robot.power == 90


robot = RobotController(
    x=5,
    y=10,
    power=50
)

robot.execute("right(5)")
robot.execute("up(10)")

assert robot.get_status() == {
    "x": 10,
    "y": 20,
    "power": 35
}


robot = RobotController(power=95)

robot.execute("charge(20)")

assert robot.power == 100



robot = RobotController(power=20)

robot.execute("move(5,-3)")

assert robot.get_status() == {
    "x": 5,
    "y": -3,
    "power": 12
}


robot = RobotController(
    x=10,
    y=10,
    power=30
)

robot.execute("move(-4,6)")

assert robot.get_status() == {
    "x": 6,
    "y": 16,
    "power": 20
}



try:
    robot = RobotController(power=5)

    robot.execute("right(10)")

    raise AssertionError(
        "ValueError was not raised"
    )

except ValueError:
    pass




try:
    robot = RobotController()

    robot.execute("up(10,20)")

    raise AssertionError(
        "TypeError was not raised"
    )

except TypeError:
    pass



try:
    robot = RobotController(power=50)

    robot.execute("charge(-10)")

    raise AssertionError(
        "ValueError was not raised"
    )

except ValueError:
    pass