class FormulaParser:


    def __init__(self, code):
        self.code = code
        self.operators = {
        "add": self._add,
        "multiply": self._multiply,
        "negative": self._negative,
        "subtract": self._subtract,
        }

    def _subtract(self, value1, value2, *args):
        if args:
            raise TypeError("subtract requires two arguments")
        return self.get_value(value1) - self.get_value(value2)
        

    def _add(self, *args):
        if len(args) < 2:
            raise TypeError("add requires at least two arguments")

        return sum(self.get_value(arg) for arg in args)

    def _multiply(self, *args):
        if len(args) < 2:
            raise TypeError("multiply requires at least two arguments")

        result = 1

        for arg in args:
            result *= self.get_value(arg)
        return result

    def _negative(self, value, *args):
        if args:
            raise TypeError("negative requires one argument")
        return -self.get_value(value)

    def get_value(self, code=None):
        if code is None:
            code = self.code

        for operator in self.operators:
            if not code.startswith(operator + "(") or not code.endswith(")"):
                continue

            args = self._get_args(code[len(operator) + 1:-1])
            return self.operators[operator](*args)

        return int(code)


    def _get_args(self, code):
        start = 0
        level = 0
        result = []

        for i, character in enumerate(code):
            if character == "(":
                level += 1
            elif character == ")":
                level -= 1
            elif character == "," and level == 0:
                result.append(code[start:i])
                start = i + 1

        result.append(code[start:])
        return result


# Tests

assert FormulaParser("add(10,20)").get_value() == 30
assert FormulaParser("multiply(3,4)").get_value() == 12
assert FormulaParser("negative(10)").get_value() == -10
assert FormulaParser("add(10,multiply(2,5))").get_value() == 20
assert FormulaParser("multiply(add(2,3),4)").get_value() == 20
assert FormulaParser("subtract(10,3)").get_value() == 7
assert FormulaParser("subtract(multiply(3,4),add(2,3))").get_value() == 7
