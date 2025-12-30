import random

NUM_DIGITS = 5
MAX_GUESSES = 10


def main():
    print(
        """Bagels, a deductive game.
By Turhai Faradzhov.
I am thinking of a {}-digit number with no repeated digits.
Try to guess what it is. Here are some clues:
When I say:            That means:
   Pico               One digit is correct but in wrong position
   Fermi              One digit is correct but in wrong position
   Bagels             No digit is correct


For example, if the secret number was 248 and your guess was 843, the
clues would be Fermi Pico.""".format(
            NUM_DIGITS
        )
    )

    while True:
        secret_num = get_secret_num()
        print("I have thought up a number")
        print("You have {} guesses to get it".format(MAX_GUESSES))

        num_guesses = 1
        while num_guesses <= MAX_GUESSES:
            guess = input("Guess #{}: ".format(num_guesses))

            # Validate guess
            if not guess.isdigit() or len(guess) != NUM_DIGITS:
                print("Invalid guess. Please enter a", NUM_DIGITS, "-digit number.")
                continue

            clues = get_clues(guess, secret_num)
            print(clues)
            num_guesses += 1

            if guess == secret_num:
                break
        if num_guesses > MAX_GUESSES:
            print("You ran out of guesses")
            print("The answer was {}.".format(secret_num))

        print("Do you want to play again? (yes/no)")
        if not input(">").lower().startswith("y"):
            break

    print("Thanks for playing!")


def get_secret_num():
    """Generates a random number with no repeated digits."""
    secret_num = ""
    while len(secret_num) < NUM_DIGITS:
        digit = str(random.randint(0, 9))
        if digit not in secret_num:
            secret_num += digit
    return secret_num


def get_clues(guess, secret_num):
    if guess == secret_num:
        return "You got it!"

    clues = []
    for i in range(len(guess)):
        if guess[i] == secret_num[i]:
            clues.append("Fermi")
        elif guess[i] in secret_num:
            clues.append("Pico")

    if len(clues) == 0:
        return "Bagels"
    else:
        clues.sort()
        return "".join(clues)


if __name__ == "__main__":
    main()
