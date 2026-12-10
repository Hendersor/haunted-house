"""Questions to the player that keep asking until the answer is valid."""


def ask_number(prompt, convert, minimum, maximum):
    while True:
        answer = input(prompt)
        try:
            number = convert(answer)
        except ValueError:
            print("That is not a number. Try again.")
            continue
        if minimum <= number <= maximum:
            return number
        print(f"Choose a number between {minimum} and {maximum}.")
