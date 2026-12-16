
import random
import string
from collections import Counter


# -------------------------------
# NUMBER GUESSING GAME
# -------------------------------

def guessing_game():
    best_score = 0

    while True:
        secret_number = random.randint(1, 100)
        attempts = 0
        max_attempts = 7
        score = 100

        print("\n===== NUMBER GUESSING GAME =====")
        print("Guess a number between 1 and 100")
        print("You have 7 attempts!")
        print("Each wrong guess reduces 10 points.")

        while attempts < max_attempts:
            try:
                guess = int(input("\nEnter your guess: "))

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")
                    continue

            except ValueError:
                print("Invalid input! Enter a whole number.")
                continue

            attempts += 1

            if guess == secret_number:
                print("\nCorrect! You won!")
                print("Attempts:", attempts)
                print("Your score:", score)

                if score > best_score:
                    best_score = score

                break

            elif guess < secret_number:
                print("Too low!")

            else:
                print("Too high!")

            score = max(0, score - 10)
            print("Remaining attempts:", max_attempts - attempts)
            print("Current score:", score)

        else:
            print("\nGame Over!")
            print("The correct number was:", secret_number)
            print("Your score:", score)

        print("Best score:", best_score)

        play_again = input("\nPlay again? (yes/no): ").lower()

        if play_again != "yes":
            break


# -------------------------------
# WORD COUNTER
# -------------------------------

def word_counter():
    filename = input("\nEnter text filename (default: sample.txt): ")

    if not filename.strip():
        filename = "sample.txt"

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

        # Convert to lowercase
        text = text.lower()

        # Remove punctuation
        text = text.translate(
            str.maketrans("", "", string.punctuation)
        )

        # Split into words
        words = text.split()

        # Count word frequency
        word_counts = Counter(words)

        print("\n===== WORD FREQUENCY REPORT =====")

        if not words:
            print("The file is empty!")
            return

        print("\nMost Common 10 Words:")
        print("-------------------------")
        print(f"{'Word':<20} {'Count':>5}")
        print("-------------------------")

        for word, count in word_counts.most_common(10):
            print(f"{word:<20} {count:>5}")

        print("-------------------------")
        print("Total words:", len(words))
        print("Unique words:", len(word_counts))

    except FileNotFoundError:
        print("Error: File not found!")
        print("Please check the filename and try again.")


# -------------------------------
# MAIN MENU
# -------------------------------

def main():
    while True:
        print("\n================================")
        print(" NUMBER GUESSING & WORD COUNTER")
        print("================================")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a Text File")
        print("3. Quit")
        print("================================")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            guessing_game()

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("\nThank you for using the program!")
            break

        else:
            print("Invalid choice! Please select 1, 2 or 3.")


if __name__ == "__main__":
    main()
