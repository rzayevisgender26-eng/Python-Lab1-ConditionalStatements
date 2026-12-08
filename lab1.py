"""Lab 1: Conditional Statements and Decision-Making in Python
Task 1: BMI calculator
Task 2: Chinese Zodiac calculator
Task 3: Birthday guessing game
Bonus: input validation, error handling, menu, repeat option
"""


def read_float(prompt, min_value=0.0):
    """Keep asking until the user enters a number greater than min_value."""
    while True:
        try:
            value = float(input(prompt).replace(",", "."))
            if value <= min_value:
                print("Error: value must be greater than", min_value)
                continue
            return value
        except ValueError:
            print("Error: please enter a valid number.")


def read_int(prompt, min_value, max_value):
    """Keep asking until the user enters an integer in [min_value, max_value]."""
    while True:
        try:
            value = int(input(prompt))
            if value < min_value or value > max_value:
                print(f"Error: enter a number between {min_value} and {max_value}.")
                continue
            return value
        except ValueError:
            print("Error: please enter a whole number.")


def ask_repeat():
    answer = read_int("Repeat this program? Enter 1 for Yes and 0 for No: ", 0, 1)
    return answer == 1


# ---------------- Task 1 ----------------
def bmi_calculator():
    print("\n--- BMI Calculator ---")
    weight = read_float("Enter weight (kg): ")
    height = read_float("Enter height (m): ")

    bmi = weight / (height * height)
    print(f"BMI = {bmi:.2f}")

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25.0:
        category = "Normal Weight"
    elif bmi < 30.0:
        category = "Overweight"
    else:
        category = "Obese"
    print("Category:", category)


# ---------------- Task 2 ----------------
def zodiac_calculator():
    print("\n--- Chinese Zodiac Calculator ---")
    year = read_int("Enter your birth year: ", 1, 9999)

    remainder = year % 12
    if remainder == 0:
        sign = "Monkey"
    elif remainder == 1:
        sign = "Rooster"
    elif remainder == 2:
        sign = "Dog"
    elif remainder == 3:
        sign = "Pig"
    elif remainder == 4:
        sign = "Rat"
    elif remainder == 5:
        sign = "Ox"
    elif remainder == 6:
        sign = "Tiger"
    elif remainder == 7:
        sign = "Rabbit"
    elif remainder == 8:
        sign = "Dragon"
    elif remainder == 9:
        sign = "Snake"
    elif remainder == 10:
        sign = "Horse"
    else:
        sign = "Sheep"

    print("Your Chinese Zodiac sign is:", sign)


# ---------------- Task 3 ----------------
SET1 = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31]
SET2 = [2, 3, 6, 7, 10, 11, 14, 15, 18, 19, 22, 23, 26, 27, 30, 31]
SET3 = [4, 5, 6, 7, 12, 13, 14, 15, 20, 21, 22, 23, 28, 29, 30, 31]
SET4 = [8, 9, 10, 11, 12, 13, 14, 15, 24, 25, 26, 27, 28, 29, 30, 31]
SET5 = [16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]


def birthday_game():
    print("\n--- Birthday Guessing Game ---")
    print("Think of your birthday (day of the month, 1-31).")

    sets = [SET1, SET2, SET3, SET4, SET5]
    values = [1, 2, 4, 8, 16]
    day = 0

    for i in range(5):
        print(f"\nSet {i + 1}:")
        print(*sets[i])
        print("Is your birthday included in this set?")
        answer = read_int("Enter 1 for Yes and 0 for No: ", 0, 1)
        if answer == 1:
            day += values[i]

    if day == 0:
        print("\nNo valid day found. Your birthday must be between 1 and 31.")
    else:
        print("\nYour birthday is:", day)


# ---------------- Menu ----------------
def main():
    while True:
        print("\n===== MAIN MENU =====")
        print("1. BMI Calculator")
        print("2. Chinese Zodiac Calculator")
        print("3. Birthday Guessing Game")
        print("0. Exit")
        choice = read_int("Choose an option: ", 0, 3)

        if choice == 0:
            print("Goodbye!")
            break

        while True:
            if choice == 1:
                bmi_calculator()
            elif choice == 2:
                zodiac_calculator()
            else:
                birthday_game()
            if not ask_repeat():
                break


if __name__ == "__main__":
    main()
