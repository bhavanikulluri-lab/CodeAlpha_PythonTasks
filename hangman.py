import random


WORDS = ["python", "program", "computer", "keyboard", "internet"]
MAX_WRONG_GUESSES = 6

HANGMAN_STAGES = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========""",
]


def play_round():
    word = random.choice(WORDS)
    guessed = ["_"] * len(word)
    wrong_guesses = 0
    used_letters = set()

    print("\n=== HANGMAN GAME ===")
    print("Guess the word one letter at a time.")

    while wrong_guesses < MAX_WRONG_GUESSES and "_" in guessed:
        print(HANGMAN_STAGES[wrong_guesses])
        print("\nWord:", " ".join(guessed))
        print("Used letters:", ", ".join(sorted(used_letters)) or "None")
        print("Wrong guesses left:", MAX_WRONG_GUESSES - wrong_guesses)

        letter = input("Enter a letter: ").lower().strip()

        if len(letter) != 1 or not letter.isalpha():
            print("Please enter a single letter.\n")
            continue

        if letter in used_letters:
            print("You already guessed that letter.\n")
            continue

        used_letters.add(letter)

        if letter in word:
            for index, character in enumerate(word):
                if character == letter:
                    guessed[index] = letter
            print("Correct!\n")
        else:
            wrong_guesses += 1
            print("Wrong!\n")

    print(HANGMAN_STAGES[wrong_guesses])
    if "_" not in guessed:
        print("\nYou won! The word was:", word)
    else:
        print("\nGame over! The word was:", word)


def main():
    while True:
        play_round()
        again = input("\nPlay again? (yes/no): ").lower().strip()
        if again not in ("yes", "y"):
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()