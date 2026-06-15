class Calculator:

    def __init__(self):

        pass



    def sum(self, a, b):

        return a + b



    def diff(self, a, b):

        return a - b



    def multiply(self, a, b):

        return a * b



    def divide(self, a, b):

        if b != 0:

            return a / b

        else:

            print("Error: Division by zero")

            return None



class CalculatorApp:

    def __init__(self):

        self.calculator = Calculator()



    def get_input(self):

        try:

            num1 = float(input("Enter first number: "))

            num2 = float(input("Enter second number: "))

            return num1, num2

        except ValueError:

            print("Invalid input. Please enter numeric values.")

            return None, None



    def get_operation(self):

        return input("Choose operation (sum, diff, multiply, divide): ")



    def execute(self):

        print("Welcome to the simple calculator!")

        num1, num2 = self.get_input()

        if num1 is None or num2 is None:

            return



        operation = self.get_operation()



        if operation == 'sum':

            result = self.calculator.sum(num1, num2)

        elif operation == 'diff':

            result = self.calculator.diff(num1, num2)

        elif operation == 'multiply':

            result = self.calculator.multiply(num1, num2)

        elif operation == 'divide':

            result = self.calculator.divide(num1, num2)

        else:

            print("Invalid operation")

            result = None



        if result is not None:

            print(f"The result is: {result}")



if __name__ == "__main__":

    app = CalculatorApp()

    app.execute()

