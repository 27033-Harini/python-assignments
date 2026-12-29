### Python's Philosophy - Zen of Python

#### Principles

- **The Zen of Python** encapsulates the fundamental ideas of python programming language which are mainly easier readability, understandable 

##### Beautiful is better than ugly**

- Refers to writing code which is easier for understanding, maintaining and debugging. This principle encourages the code to be aesthetically beatiful too.

**Example:**
```python
first_number: int = 10;
second_number: int = 20;
print(first_number + second_number)
```

##### Explicit is better than implicit

- Refers to clarity. Explicit code minimizes the possibility of misunderstandings by making the intent clear to reader. This principle applies to explicitness in function signatures, naming conventions, and program structure as a whole

**Example:**
```python
def calculate_area(length, width):
    return length*width
```

##### Simple is better than complex

- Simple solutions are less likely to have flaws, easier to deploy, and sturdy. When given the option between a simple and a complex solution, python encourage to choose the simple solution
- 


**Example**
```python
number = 10
if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```

##### Complex is better than complicated

- There are situations in which complexity is required to properly address an issue. Simple, intelligeble solutions are preferable to complicated ones.

**Example:**
```python
def calculate_total(prices):
    return sum(prices)
```
- Python provides built in functions and libraries to manage complexity

##### Flat is better than nested

- It might be difficult to read and comprehend nested code. Python encourages flat structure whenever it can, which lowers the number of indentation levels and simplefies the code.

**Example:**
```python
def check_number(number):
    if number <= 0:
        return "Invalid"

    if number % 2 == 0:
        return "Even"

    return "Odd"
```

##### Sparse is better than dense

- Code that uses necessary spaces and gaps is easier to read. Well-spaced code is easier to read and debug compared to dense code.

**Example:**
```python
x = 10
y = 20

z = x + y

print(z)
```

##### Readability counts

- Since code is read more than it is created, it should be readable for others. This might be a help for ourselves to understand code later in the future. The usage of distinct variable names, comments, and standardized formatting are all motivated by this idea.

**Example:**
```python
def calculate_discount(price, discount_percentage):
    return price * discount_percentage / 100
```

##### Special cases aren't special enough to break the rules

- Even for unique situations, we need to follow consistency.
-  For consistency and predictability to be maintained, the rules must be adhered to.

##### Although practicality beats purity

- The pragmatic is prioritized over the pure theory. Sometimes idealistic ideas that could be unduly complex or challenging to implement are preferable to workable, requirement-compliant practical alternatives.

##### Errors should never pass silently

- Errors should not be ignored, as they might indicate something wrong with the program.
- Python encourages proper error handling so that issues can be identified and resolved rather than going unnoticed.

**Example:**
```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
```

##### Unless explicitly silenced

- There might be situations where certain errors are expected and do not need to interrupt the program.
- In such cases, Python allows us to intentionally handle or ignore specific errors when there is a valid reason.

**Example:**
```python
try:
    number = int("abc")
except ValueError:
    pass
```
- Here, the error is intentionally ignored using `pass`. However, this should only be done when ignoring the error is acceptable.


##### In the face of ambiguity, refuse the temptation to guess

- When something is unclear, we should avoid making assumptions about what the program is supposed to do.
- Python encourages clear instructions and predictable behavior rather than guessing the intended result.

**Example:**
```python
def calculate_area(length, width):
    if length is None or width is None:
        raise ValueError("Length and width must be provided")

    return length * width
```
- Instead of assuming missing values, the function raises an error.


##### There should be one, and preferably only one, obvious way to do it

- Python encourages developers to follow a clear and commonly accepted approach to solving problems.
- Having a standard way of performing an operation makes the code easier to understand and maintain.

**Example:**
```python
numbers = [10, 20, 30]

for number in numbers:
    print(number)
```
- Using a `for` loop is a straightforward way to iterate through a collection in Python.


##### Although that way may not be obvious at first unless you're Dutch

- Sometimes the most suitable approach might not be immediately obvious, especially for someone new to Python.
- As we become more familiar with Python's features and conventions, we can identify better ways to solve problems.
- The reference to Dutch is a humorous reference to Python's creator, Guido van Rossum.

**Example:**
```python
numbers = [1, 2, 3, 4, 5]

squares = [number ** 2 for number in numbers]

print(squares)
```
- List comprehension might initially look unfamiliar, but it is a common Python approach to creating lists from existing collections.


##### Now is better than never

- It is better to start implementing a useful solution rather than postponing it indefinitely.
- Python encourages taking action and making improvements when they are needed.

**Example:**
```python
def greet_user(name):
    print("Hello,", name)

greet_user("Harini")
```
- A simple working solution can be implemented first and improved later if additional requirements arise.


##### Although never is often better than right now

- This principle reminds us that rushing into implementation without proper understanding can create unnecessary problems.
- Sometimes it is better to delay a change rather than introduce an incorrect or poorly designed solution.

**Example:**
```python
def divide_numbers(a, b):
    if b == 0:
        return "Division by zero is not allowed"

    return a / b

print(divide_numbers(10, 0))
```
- Checking for possible errors before performing an operation helps avoid unnecessary failures.


##### If the implementation is hard to explain, it's a bad idea

- If a solution is difficult to explain or understand, it might be unnecessarily complicated.
- Python encourages developers to write code that can be easily understood by others.

**Example:**
```python
numbers = [10, 20, 30, 40]

total = sum(numbers)

print(total)
```
- Using the built-in `sum()` function is easier to explain than implementing unnecessary calculations for the same operation.


##### If the implementation is easy to explain, it may be a good idea

- A solution that is easy to explain is generally easier to understand, maintain, and debug.
- However, simplicity alone does not guarantee that the implementation is correct or efficient.

**Example:**
```python
def is_even(number):
    return number % 2 == 0

print(is_even(10))
```
- The function clearly checks whether a number is divisible by two.
- Its purpose and implementation are easy to explain.


##### Namespaces are one honking great idea - let's do more of those!

- Namespaces help organize variables, functions, and classes by grouping them under specific names.
- They help prevent naming conflicts when different parts of a program use the same identifiers.
- Python supports namespaces through modules, classes, functions, and packages.

**Example:**
```python
import math

number = 25

print(math.sqrt(number))
```
- Here, `sqrt()` belongs to the `math` module.
- Using `math.sqrt()` clearly identifies where the function comes from and avoids naming conflicts.