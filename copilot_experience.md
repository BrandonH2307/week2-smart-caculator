# My GitHub Copilot Experience: Smart Calculator

## What I asked Copilot to create

I asked Copilot to help me build a beginner-friendly Python calculator for my
Week 2 assignment. The calculator should do addition, subtraction,
multiplication, and division, and include input validation, protection against
division by zero, a calculation history, a search feature, and a simple menu.
I later asked to add a brute-force equation search for expressions containing
`x`, a step-by-step visualization, and a menu for using those tools.

## Prompts I used

My first request was:

> prompt 1- build my smart caculator

I then clarified the assignment with a more detailed prompt:

> I am working on a Week 2 Python assignment called Smart Calculator. Help me
> build a beginner-friendly calculator in calculator_with_search.py.
>
> - Allow users to add, subtract, multiply, and divide.
> - Allow users to enter numbers.
> - Include input validation and error handling.
> - Prevent division by zero.
> - Keep a history of previous calculations.
> - Include a search feature that allows users to search their calculation history.
> - Create a simple menu that is easy to navigate.
> - Add comments explaining the code.
> - Keep everything organized and appropriate for a beginner learning Python.

I then asked Copilot to create `solve_for_x(expression, target)` that tests
values from -100 to 100 in steps of 0.1 and returns the closest result. I asked
for `visualize_search(expression, target)` to print the tested values and
results, using a smaller range for the output. Finally, I asked for
`equation_solver_menu()` to collect an expression and target, show the answer,
and offer the visualization.

For this document, I asked Copilot to cover what I requested, the prompts,
what it helped build, problems and fixes, what I learned, and any changes I
made after reviewing the code. I asked it not to invent experiences.

## What Copilot helped me build

Copilot helped me organize the program into small functions for displaying the
menu, reading numbers, performing calculations, showing history, and searching
history. It also helped connect those pieces in a loop so I can do more than one
calculation before choosing to exit. Successful calculations are saved so they
can be viewed or searched later.

For the equation solver, Copilot helped add a search that tests x values in
0.1 steps and compares each expression result with the target. The visualizer
prints each tested value in a smaller range, and the menu gives me a way to run
the search and optionally see those steps.

## Problems I encountered and how I fixed them

My first request was very short and did not explain the assignment features. I
fixed that by following up with a detailed list of requirements. The Python file
was empty when I started, so there was no existing calculator code to build on.
I have not encountered a specific Python runtime error in this conversation, so
I cannot honestly describe fixing one.

## What I learned

I learned that Python can convert number input to `float` values and use
`try`/`except` to handle text that is not a valid number. I also learned that
division by zero needs to be checked instead of being treated like a normal
calculation. Keeping repeated tasks in functions makes the program easier to
read and organize. A brute-force search can test many possible x values,
calculate each result, and keep the value with the smallest distance from the
target.

Using Copilot can help turn a list of requirements into a program structure,
but a clear prompt matters. I should still read the generated code and test it
with normal and invalid inputs rather than assuming it works just because it
was generated.

## Changes I made after reviewing the code

I did not make manual code edits after reviewing the generated code. Instead,
I followed up with more requests to add the equation search, its visualization,
and a menu option for using them. I should still review and test the code
myself, then record any manual changes I make.