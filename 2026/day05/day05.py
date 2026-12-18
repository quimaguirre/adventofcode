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
    return int((str(screen_num)).replace(a, b))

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

print(bksp(123))
