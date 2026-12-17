
import math
#for more mathematical features
import sys
#tagabukas ng special other tools
from collections.abc import Callable, Sequence
#kukuha us ng laman na may rules which is abc(Abstract Base CLasess)
#ang kukunin is sequence and callable

#function that accepts string
InputFunction = Callable[[str], str]
#function that accept but returns nothing
OutputFunction = Callable[[str], None]

#for colors sa code
_BABY_PINK = "\033[38;2;255;182;193m"
_RESET_COLOR = "\033[0m"


def _pink_input(prompt: str) -> str:
    #using stdout sa sys to make the color pink 
    sys.stdout.write(f"{_BABY_PINK}{prompt}") #para lahat ng isusulat sa terminal penk
    sys.stdout.flush() #flush paa mapakita agad sa terminal
    try:
        return input() #get the user's input
    finally:
        sys.stdout.write(_RESET_COLOR)
    
        sys.stdout.flush()


def _pink_output(message: str) -> None: #return type annotation: if ano nakalaay yun lang kaya none
  # displaying pink to terminal
    print(f"{_BABY_PINK}{message}{_RESET_COLOR}")

#para walang error na infinity dapat finite lng
def _finite_result(value: float) -> float:
    #bawal infinite para carry ng calcu magsend ng output kasya
    if isinstance(value, complex): 
        #isintance kung itong value ay complex
        #possible na error so valueerror
        raise ValueError("A complex number is not supported.")
    if not math.isfinite(value):
        raise ArithmeticError("Result is infinite and cannot be displayed.")
    return value

#addition
def add(a: float, b: float) -> float:
    return _finite_result(a + b)

#substraction
def subtract(a: float, b: float) -> float:
    return _finite_result(a - b)

#multiplication
def multiply(a: float, b: float) -> float:
    return _finite_result(a * b)

#division
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    return _finite_result(a / b)

#modulus
def modulus(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Modulus by zero is not allowed.")
    return _finite_result(a % b)

#powerrr graahhhh raaahh
def power(base: float, exponent: float) -> float:
    return _finite_result(base**exponent)

#sqwirut
def square_root(number: float) -> float:
    if number < 0:
        raise ValueError("Cannot calculate the square root of a negative number.")
    return _finite_result(math.sqrt(number))

#pirsint uwu
def percentage(number: float, percent: float) -> float:
    return _finite_result(number * percent / 100)

#facttorial
def factorial(number: int) -> int:
    if isinstance(number, bool) or not isinstance(number, int):
        raise ValueError("Factorial requires a whole number.")
    if number < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if number > 1000:
        raise ValueError("For this project, factorial is limited to 1000.")
    return math.factorial(number)

#aberids
def average(numbers: Sequence[float]) -> float:
    if len(numbers) < 2:
        raise ValueError("Enter at least two numbers to calculate an average.")
    return _finite_result(sum(numbers) / len(numbers))

#gradingsystem queen
def grade_calculator(
    quiz_scores: Sequence[float], passing_mark: float = 75
) -> tuple[float, bool]:
    #Return the average and whether three quiz scores meet the passing mark.
    if len(quiz_scores) != 3:
        raise ValueError("The grade calculator requires exactly three quiz scores.")
    if any(not math.isfinite(score) or not 0 <= score <= 100 for score in quiz_scores):
        raise ValueError("Quiz scores must be between 0 and 100.")
    if not math.isfinite(passing_mark) or not 0 <= passing_mark <= 100:
        raise ValueError("The passing mark must be between 0 and 100.")

    grade_average = average(quiz_scores)
    return grade_average, grade_average >= passing_mark

#absolute king
def absolute_value(number: float) -> float:
    return _finite_result(abs(number))

#maximum and si minimum couple
def maximum_and_minimum(numbers: Sequence[float]) -> tuple[float, float]:
    if len(numbers) < 2:
        raise ValueError("Enter at least two numbers to find the maximum and minimum.")
    return max(numbers), min(numbers)

#celcius to fahrenheit
def celsius_to_fahrenheit(celsius: float) -> float:
    return _finite_result((celsius * 9 / 5) + 32)

#fah to cel
def fahrenheit_to_celsius(fahrenheit: float) -> float:
    return _finite_result((fahrenheit - 32) * 5 / 9)

#cirkul
def circle_area(radius: float) -> float:
    if radius < 0:
        raise ValueError("Radius cannot be negative.")
    return _finite_result(math.pi * radius**2)

#minecraft
def square_area(side: float) -> float:
    if side < 0:
        raise ValueError("Side length cannot be negative.")
    return _finite_result(side**2)

#lamesang shape
def rectangle_area(length: float, width: float) -> float:
    if length < 0 or width < 0:
        raise ValueError("Side lengths cannot be negative.")
    return _finite_result(length * width)

#egypt
def triangle_area(base: float, height: float) -> float:
    if base < 0 or height < 0:
        raise ValueError("Base and height cannot be negative.")
    return _finite_result(base * height / 2)

#yung menu
#OutputFunction kanina para tawagin ang print na idisplay sa show
def print_menu(output_fn: OutputFunction = print) -> None:

    
    output_fn("=" * 48)
    output_fn("             PYTHON-BASED CALCULATOR")
    output_fn("=" * 48)
    output_fn("")
    output_fn(" OPERATIONS ")
    output_fn("[1] Addition")
    output_fn("[2] Subtraction")
    output_fn("[3] Multiplication")
    output_fn("[4] Division")
    output_fn("[5] Modulus")
    output_fn("[6] Power")
    output_fn("[7] Square Root")
    output_fn("[8] Exit")
    output_fn("")
    output_fn("ADDITIONAL FEATURES")
    output_fn("[9] Percentage")
    output_fn("[10] Factorial")
    output_fn("[11] Average")
    output_fn("[12] Absolute Value")
    output_fn("[13] Maximum and Minimum")
    output_fn("[14] Temperature Conversion")
    output_fn("[15] Area Calculator")
    output_fn("[16] Grade Calculator")
    output_fn("")
    output_fn("=" * 48)

#to read the number na nilagay ng user
#prompt yung ask mo sa user ay strrrr 
#yung input ang kukuha ng answer ng user 
#output function syempre para sa print
def _read_number(prompt: str, input_fn: InputFunction, output_fn: OutputFunction) -> float:
    #asking user till the number is finite
    while True: #loops to keep asking ngani
        try:
            number = float(input_fn(prompt)) #ito yung nilagayy na number
            if not math.isfinite(number): 
                raise ValueError
            return number
        except ValueError:
            output_fn("Please enter a finite number.")

#a grading calcu
#function is to read the grade

def _read_grade(prompt: str, input_fn: InputFunction, output_fn: OutputFunction) -> float:
    
    while True:
        grade = _read_number(prompt, input_fn, output_fn)
        if 0 <= grade <= 100:
            return grade
        output_fn("Please enter a score from 0 to 100.") #print na o ah kanina nilagay

#read if passed or nah sa grading to
def _read_passing_mark(input_fn: InputFunction, output_fn: OutputFunction) -> float:
     
    while True: #
        entered_mark = input_fn("Enter to see result ").strip()
        if not entered_mark:
            return 75
        try:
            passing_mark = float(entered_mark)
            if not math.isfinite(passing_mark):
                raise ValueError
        except ValueError:
            output_fn("Please enter a finite number from 0 to 100.")
            continue

        if 0 <= passing_mark <= 100:
            return passing_mark
        output_fn("Invalid passing mark. Please enter a score from 0 to 100.")

#reads int and ACCEPTING INPUTS NA FLOAT function
def _read_integer(prompt: str, input_fn: InputFunction, output_fn: OutputFunction) -> int:
    
    while True:
        try: 
            value = float(input_fn(prompt))
            if not math.isfinite(value) or not value.is_integer():
                raise ValueError
            return int(value)
        except ValueError:
            output_fn("Invalid input. Please enter a whole number.")


def _read_count(
    prompt: str, input_fn: InputFunction, output_fn: OutputFunction, minimum: int = 2
) -> int:
    
    while True:
        count = _read_integer(prompt, input_fn, output_fn)
        if minimum <= count <= 1000:
            return count
        output_fn(f"Please enter a number from {minimum} to 1000.")

#imblis float result integer lalabas
def _format_number(number: int | float) -> str:
    
    if isinstance(number, float) and number.is_integer():
        return str(int(number))
    return str(number)  #reasons why int nalabas sa add,sub,multipky


def _read_number_list(
    count: int, input_fn: InputFunction, output_fn: OutputFunction
) -> list[float]:
    numbers = []
    for index in range(count):
        numbers.append(_read_number(f"Enter number {index + 1}: ", input_fn, output_fn))
    return numbers

#loob ng temperature conversion
def _run_temperature_converter(input_fn: InputFunction, output_fn: OutputFunction) -> None:
    output_fn("[1] Celsius to Fahrenheit")
    output_fn("[2] Fahrenheit to Celsius")
    
    conversion = input_fn("Choose a conversion: ").strip()

    if conversion == "1":
        temperature = _read_number("Enter temperature in Celsius: ", input_fn, output_fn)
        result = celsius_to_fahrenheit(temperature)
        output_fn(f"Result: {_format_number(result)} °F")

    elif conversion == "2":
        temperature = _read_number("Enter temperature in Fahrenheit: ", input_fn, output_fn)
        result = fahrenheit_to_celsius(temperature)
        output_fn(f"Result: {_format_number(result)} °C")

    else:
        output_fn("Invalid conversion choice. Please choose 1 or 2.")

#para to sa loob ng area calcu
def _run_area_calculator(input_fn: InputFunction, output_fn: OutputFunction) -> None:
    output_fn("[1] Circle")
    output_fn("[2] Square")
    output_fn("[3] Rectangle")
    output_fn("[4] Triangle")
    shape = input_fn("Choose a shape: ").strip()

    if shape == "1":
        result = circle_area(_read_number("Enter radius: ", input_fn, output_fn))

    elif shape == "2":
        result = square_area(_read_number("Enter side length: ", input_fn, output_fn))

    elif shape == "3":
        length = _read_number("Enter length: ", input_fn, output_fn)
        width = _read_number("Enter width: ", input_fn, output_fn)
        result = rectangle_area(length, width)

    elif shape == "4":
        base = _read_number("Enter base: ", input_fn, output_fn)
        height = _read_number("Enter height: ", input_fn, output_fn)
        result = triangle_area(base, height)

    else:
        output_fn("Invalid shape choice. Please choose 1, 2, 3, or 4.")
        return

    output_fn(f"Area: {_format_number(result)} square units")


def _run_grade_calculator(input_fn: InputFunction, output_fn: OutputFunction) -> None:
    quiz_scores = [
        _read_grade(f"Enter Quiz {quiz_number}: ", input_fn, output_fn)
        for quiz_number in range(1, 4)
    ]
    passing_mark = _read_passing_mark(input_fn, output_fn)
    grade_average, passed = grade_calculator(quiz_scores, passing_mark)
    output_fn(f"Average: {grade_average:.2f}")
    output_fn(f"Status: {'PASSED' if passed else 'FAILED'}")

#collects the input num tas irrun
def _run_operation(
    choice: str, input_fn: InputFunction, output_fn: OutputFunction
) -> None:
    
    if choice == "1":
        first = _read_number("Enter first number: ", input_fn, output_fn)
        second = _read_number("Enter second number: ", input_fn, output_fn)
        result = add(first, second)
        output_fn(f"Result: {_format_number(result)}")

    elif choice == "2":
        first = _read_number("Enter first number: ", input_fn, output_fn)
        second = _read_number("Enter second number: ", input_fn, output_fn)
        result = subtract(first, second)
        output_fn(f"Result: {_format_number(result)}")

    elif choice == "3":
        first = _read_number("Enter first number: ", input_fn, output_fn)
        second = _read_number("Enter second number: ", input_fn, output_fn)
        result = multiply(first, second)
        output_fn(f"Result: {_format_number(result)}")

    elif choice == "4":
        first = _read_number("Enter first number: ", input_fn, output_fn)
        second = _read_number("Enter second number: ", input_fn, output_fn)
        result = divide(first, second)
        output_fn(f"Result: {_format_number(result)}")

    elif choice == "5":
        first = _read_number("Enter first number: ", input_fn, output_fn)
        second = _read_number("Enter second number: ", input_fn, output_fn)
        result = modulus(first, second)
        output_fn(f"Result: {_format_number(result)}")

    elif choice == "6":
        base = _read_number("Enter base: ", input_fn, output_fn)
        exponent = _read_number("Enter exponent: ", input_fn, output_fn)
        result = power(base, exponent)
        output_fn(f"Result: {_format_number(result)}")

    elif choice == "7":
        number = _read_number("Enter number: ", input_fn, output_fn)
        result = square_root(number)
        output_fn(f"Result: {_format_number(result)}")

    elif choice == "9":
        number = _read_number("Enter number: ", input_fn, output_fn)
        percent = _read_number("Enter percentage: ", input_fn, output_fn)
        result = percentage(number, percent)
        output_fn(f"Result: {_format_number(result)}")

    elif choice == "10":
        number = _read_integer("Enter a non-negative whole number (0–1000): ", input_fn, output_fn)
        result = factorial(number)
        output_fn(f"Factorial: {result}")

    elif choice == "11":
        count = _read_count("How many numbers will you enter (2–1000)? ", input_fn, output_fn)
        result = average(_read_number_list(count, input_fn, output_fn))
        output_fn(f"Average: {_format_number(result)}")

    elif choice == "12":
        number = _read_number("Enter number: ", input_fn, output_fn)
        result = absolute_value(number)
        output_fn(f"Absolute Value: {_format_number(result)}")

    elif choice == "13":
        count = _read_count("How many numbers will you enter (2–1000)? ", input_fn, output_fn)
        maximum, minimum = maximum_and_minimum(_read_number_list(count, input_fn, output_fn))
        output_fn(f"Maximum: {_format_number(maximum)}")
        output_fn(f"Minimum: {_format_number(minimum)}")

    elif choice == "14":
        _run_temperature_converter(input_fn, output_fn)

    elif choice == "15":
        _run_area_calculator(input_fn, output_fn)

    elif choice == "16":
        _run_grade_calculator(input_fn, output_fn)

#runs the menu hanggat wala pa exit ung user
def run_calculator(input_fn: InputFunction = input, output_fn: OutputFunction = print) -> None:
    
    while True:
        print_menu(output_fn) #ito yung kanina ididsplay siya sa terminal
        try:
            choice = input_fn("Enter your choice: ").strip()
        except (EOFError, KeyboardInterrupt):
            output_fn("\nThankksss, Goodbye!")
            return

        if choice == "8":
            output_fn("Matsala po Thanks for using the calculator, Goodbye!")
            return
         #if ever yung ininput ng user wala sa list na to 
        if choice not in {
            "1",
            "2",
            "3",
            "4",
            "5",
            "6",
            "7",
            "9",
            "10",
            "11",
            "12",
            "13",
            "14",
            "15",
            "16",
        }: #ito yung result if waley
            output_fn("Invalid choice. Please select an option from the menu.")
            continue 

        try:
            _run_operation(choice, input_fn, output_fn)
        except (ArithmeticError, ValueError) as error:
            output_fn(f"ERROR: {error}")

        try:
            input_fn("Press Enter to continue...")
        except (EOFError, KeyboardInterrupt):
            output_fn("\nInput ended. Goodbye!")
            return


if __name__ == "__main__":
    run_calculator(input_fn=_pink_input, output_fn=_pink_output)
