class TextProcessor:

    def __init__(self, command):
        self.command = command
        self.operators = {
        "upper": self._upper,
        "lower": self._lower,
        "repeat": self._repeat,
        "replace": self._replace,
        }

    def _replace(self, value, old, new, *args):
        if args:
            raise TypeError("upper accepts three argument")
        return self.get_value(value).replace(
            self.get_value(old), self.get_value(new)
        )

    def _upper(self, value, *args):
        if args:
            raise TypeError("upper accepts one argument")

        return self.get_value(value).upper()

    def _lower(self, value, *args):
        if args:
            raise TypeError("lower accepts one argument")

        return self.get_value(value).lower()

    def _repeat(self, value, number, *args):
        if args:
            raise TypeError("repeat accepts two arguments")

        return self.get_value(value) * int(self.get_value(number))

    def get_value(self, command=None):
        if command is None:
            command = self.command

        for operator in self.operators:
            if command.startswith(operator + "(") and command.endswith(")"):
                arguments = self._get_args(
                command[len(operator) + 1:-1]
    )
                return self.operators[operator](*arguments)
    
        return command

    def _get_args(self, command):
        result = []
        start = 0
        level = 0

        for index, character in enumerate(command):
            if character == "(":
                level += 1
            elif character == ")":
                level -= 1
            elif character == "," and level == 0:
                result.append(command[start:index])
                start = index + 1

        result.append(command[start:])
        return result


# Tests

assert TextProcessor("upper(python)").get_value() == "PYTHON"
assert TextProcessor("lower(PYTHON)").get_value() == "python"
assert TextProcessor("repeat(abc,3)").get_value() == "abcabcabc"
assert TextProcessor("upper(lower(PyThOn))").get_value() == "PYTHON"
assert TextProcessor("repeat(upper(ab),2)").get_value() == "ABAB"
assert TextProcessor("replace(hello world,world,Python)").get_value() == "hello Python"
assert TextProcessor("upper(replace(hello world,world,python))").get_value() == "HELLO PYTHON"

