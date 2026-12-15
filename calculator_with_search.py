"""A beginner-friendly calculator with searchable calculation history."""

import ast
import math
import operator


def _evaluate_node(node, x_value):
    """Evaluate one supported part of an expression using its x value."""
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            return node.value
        raise ValueError("Expressions can only contain numbers and x.")

    if isinstance(node, ast.Name):
        if node.id == "x":
            return x_value
        raise ValueError("The only variable allowed in the expression is x.")

    if isinstance(node, ast.BinOp):
        operations = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
        }
        operation = operations.get(type(node.op))
        if operation is None:
            raise ValueError("Use only +, -, *, /, and ** in the expression.")
        left_value = _evaluate_node(node.left, x_value)
        right_value = _evaluate_node(node.right, x_value)
        return operation(left_value, right_value)

    if isinstance(node, ast.UnaryOp):
        if isinstance(node.op, ast.UAdd):
            return _evaluate_node(node.operand, x_value)
        if isinstance(node.op, ast.USub):
            return -_evaluate_node(node.operand, x_value)

    raise ValueError("That part of the expression is not supported.")


def _validate_expression_node(node):
    """Make sure an expression uses only numbers, x, and basic arithmetic."""
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            return
        raise ValueError("Expressions can only contain numbers and x.")

    if isinstance(node, ast.Name):
        if node.id == "x":
            return
        raise ValueError("The only variable allowed in the expression is x.")

    if isinstance(node, ast.BinOp):
        if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow)):
            raise ValueError("Use only +, -, *, /, and ** in the expression.")
        _validate_expression_node(node.left)
        _validate_expression_node(node.right)
        return

    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
        _validate_expression_node(node.operand)
        return

    raise ValueError("That part of the expression is not supported.")


def _prepare_expression(expression):
    """Parse and check an expression before starting the search."""
    try:
        parsed_expression = ast.parse(expression, mode="eval")
    except SyntaxError as error:
        raise ValueError("Enter a valid arithmetic expression containing x.") from error

    if not any(
        isinstance(node, ast.Name) and node.id == "x"
        for node in ast.walk(parsed_expression)
    ):
        raise ValueError("The expression must contain x.")

    # Check the expression without evaluating it at x = 0, which may be invalid.
    _validate_expression_node(parsed_expression.body)
    return parsed_expression


def _search_expression(expression, target, start, end, show_steps=False):
    """Search a range for the x value whose result is closest to the target."""
    try:
        target = float(target)
    except (TypeError, ValueError) as error:
        raise ValueError("The target must be a number.") from error

    if not math.isfinite(target):
        raise ValueError("The target must be a finite number.")

    parsed_expression = _prepare_expression(expression)
    best_x = None
    best_distance = math.inf

    # Count by tenths so floating-point rounding does not skip search steps.
    for step in range(int(start * 10), int(end * 10) + 1):
        x_value = step / 10
        try:
            result = float(_evaluate_node(parsed_expression.body, x_value))
            if not math.isfinite(result):
                raise ArithmeticError("The result is not finite.")
        except (ArithmeticError, TypeError, ValueError):
            if show_steps:
                print(f"x = {x_value:.1f}: result is undefined at this value.")
            continue

        distance = abs(result - target)
        if show_steps:
            print(
                f"x = {x_value:.1f}: result = {result:g}, "
                f"distance from target = {distance:g}"
            )

        if distance < best_distance:
            best_x = x_value
            best_distance = distance

    if best_x is None:
        raise ValueError("The expression had no valid results in this search range.")
    return round(best_x, 1)


def solve_for_x(expression, target):
    """Return the x value from -100 to 100 closest to the target result."""
    # Try every tenth from -100 to 100 instead of rearranging the equation.
    return _search_expression(expression, target, -100, 100)


def visualize_search(expression, target):
    """Print a step-by-step brute-force search over a smaller range."""
    # A smaller range keeps the step-by-step output manageable.
    best_x = _search_expression(expression, target, -10, 10, show_steps=True)
    print(f"Best x value found in the visualized range: {best_x:.1f}")
    return best_x


def equation_solver_menu():
    """Ask for an expression and target, then run the brute-force search."""
    expression = input("Enter a mathematical expression containing x: ").strip()
    while True:
        try:
            target = float(input("What value should the expression equal? "))
            if not math.isfinite(target):
                print("Please enter a finite number.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    try:
        best_x = solve_for_x(expression, target)
    except ValueError as error:
        print(f"Could not search that expression: {error}")
        return

    print(f"The closest x value found is {best_x:.1f}.")
    visualize_choice = input("Would you like to visualize the search? (yes/no): ")
    if visualize_choice.strip().lower() in ("yes", "y"):
        try:
            visualize_search(expression, target)
        except ValueError as error:
            print(f"Could not visualize the search: {error}")
    elif visualize_choice.strip().lower() not in ("no", "n"):
        print("Please answer yes or no next time.")


def show_menu():
    """Display the calculator options."""
    print("\nSmart Calculator")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Show history")
    print("6. Search history")
    print("7. Solve an expression for x")
    print("8. Exit")


def get_number(prompt):
    """Ask for a number until the user enters a valid one."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def calculate(first_number, operator, second_number):
    """Perform one calculation and return its result."""
    if operator == "+":
        return first_number + second_number
    if operator == "-":
        return first_number - second_number
    if operator == "*":
        return first_number * second_number
    if operator == "/":
        if second_number == 0:
            raise ZeroDivisionError("You cannot divide by zero.")
        return first_number / second_number

    raise ValueError("That operation is not supported.")


def show_history(history):
    """Print all saved calculations, or a message if there are none."""
    if not history:
        print("There are no calculations in history yet.")
        return

    print("\nCalculation history:")
    for calculation in history:
        print(calculation)


def search_history(history):
    """Find saved calculations containing the user's search text."""
    if not history:
        print("There are no calculations to search yet.")
        return

    search_text = input("Enter a number or operator to search for: ").strip()
    matches = [
        calculation
        for calculation in history
        if search_text.lower() in calculation.lower()
    ]

    if matches:
        print("\nMatching calculations:")
        for calculation in matches:
            print(calculation)
    else:
        print("No matching calculations were found.")


def main():
    """Run the calculator until the user chooses to exit."""
    history = []
    operations = {
        "1": ("+", "add"),
        "2": ("-", "subtract"),
        "3": ("*", "multiply"),
        "4": ("/", "divide"),
    }

    while True:
        show_menu()
        choice = input("Choose an option (1-8): ").strip()

        if choice in operations:
            operator, operation_name = operations[choice]
            first_number = get_number("Enter the first number: ")
            second_number = get_number("Enter the second number: ")

            try:
                result = calculate(first_number, operator, second_number)
            except ZeroDivisionError as error:
                print(error)
                continue

            # Use a compact number format so whole-number results look tidy.
            calculation = (
                f"{first_number:g} {operator} {second_number:g} = {result:g}"
            )
            history.append(calculation)
            print(f"The result of {operation_name} is {result:g}.")
        elif choice == "5":
            show_history(history)
        elif choice == "6":
            search_history(history)
        elif choice == "7":
            equation_solver_menu()
        elif choice == "8":
            print("Goodbye!")
            break
        else:
            print("Please choose a menu option from 1 to 8.")


if __name__ == "__main__":
    main()