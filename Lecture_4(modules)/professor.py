import random


def main():
    level = get_level()
    marks = add(level)
    print(f"Score: {marks}")


def get_level():
    #getting user input
    while True:
        lvl = int(input("Level: "))
        if lvl in [1,2,3]:
            return lvl 

def generate_integer(level):
    #evaluating digits based on input
    if level == 1:
        x = random.randint(1,9)
        y = random.randint(1,9)
        return x, y
    if level == 2:
        x = random.randint(10,99)
        y = random.randint(10,99)
        return x, y
    if level == 3:
        x = random.randint(100,999)
        y = random.randint(100,999)
        return x, y

def add(l: int) -> int:
    """Sum up random numbers"""
    marks = 0
    for _ in range(10):
        try:
            x_value, y_value = generate_integer(l)
            correct_answer = x_value + y_value
            answer = int(input(f"{int(x_value)} + {int(y_value)} = "))
            if correct_answer == answer:
                marks += 1 
        except ValueError:
            print("EEE")
    return marks


if __name__ == "__main__":
    main()