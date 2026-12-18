from itertools import product

def read_button_text(button: str) -> dict[str, str]:
    """
    Reads the button text and returns the parameters to execute it.
    """
    button = button.replace("[", "").replace("]", "")
    if '*' in button:
        return {
            'function_name': 'multiply_num',
            'arguments': {'button_num': int(button[1:])},
        }
    elif '/' in button:
        return {
            'function_name': 'divide_num',
            'arguments': {'button_num': int(button[1:])},
        }
    elif '->' in button:
        a, b = button.split('->')
        return {
            'function_name': 'replace_num',
            'arguments': {'a': int(a), 'b': int(b)},
        }
    elif 'oct' in button:
        return {'function_name': 'calculate_oct', 'arguments': {}}
    elif 'bksp' in button:
        return {'function_name': 'bksp', 'arguments': {}}
    else:
        return {
            'function_name': 'append_num',
            'arguments': {'button_num': int(button)},
        }

def append_num(button_num: int, screen_num: int = 0) -> int:
    """
    Appends the button number to the right of the screen number.
    """
    if screen_num == 0:
        return button_num
    return int(str(screen_num) + str(button_num))

def multiply_num(button_num: int, screen_num: int = 0) -> int:
    """
    Multiplies to the screen number with the button number.
    """
    return screen_num * button_num

def divide_num(button_num: int, screen_num: int = 0) -> int:
    """
    Divides the screen number with the button number and rounds down the result.
    """
    return int(screen_num / button_num)

def replace_num(a: int, b: int, screen_num: int = 0) -> int:
    """
    Replaces all instances of a within the screen number by b.
    """
    return int((str(screen_num)).replace(str(a), str(b)))

def calculate_oct(screen_num: int = 0) -> int:
    """
    Replaces the screen number with the digits of its octal representation.
    """
    return int(oct(screen_num)[2:])

def bksp(screen_num: int = 0) -> int:
    """
    Removes the rightmost digit of the screen number. If the displayed value
    only had one digit, the value becomes 0 instead.
    """
    screen_num = str(screen_num)
    if len(screen_num) <= 1:
        return 0
    else:
        return int(screen_num[:-1])

with open('input.txt') as input_fd:
    buttons = input_fd.readline().strip().split(' ')

screen_num = 0
max_presses = 3
numbers = {0}
for n in range(1, max_presses + 1):
    button_combos = list(product(buttons, repeat=n))
    for button_comb in button_combos:
        screen_num = 0
        for button in button_comb:
            button_params = read_button_text(button)
            button_params['arguments']['screen_num'] = screen_num
            function = globals()[button_params['function_name']]
            screen_num = function(**button_params['arguments'])
        numbers.add(screen_num)

print(sorted(numbers))
print(sum(numbers))
