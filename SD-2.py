import random

def get_difficulty():
    print("\nChoose difficulty:")
    print("  1. Easy   — 1 to 50,  7 guesses")
    print("  2. Medium — 1 to 100, 10 guesses")
    print("  3. Hard   — 1 to 200, 8 guesses")

    choice = input("\nEnter 1, 2, or 3: ").strip()
    if choice == "1":
        return 1, 50, 7
    elif choice == "3":
        return 1, 200, 8
    else:
        return 1, 100, 10  # default to medium

def play_game():
    min_val, max_val, max_guesses = get_difficulty()
    secret = random.randint(min_val, max_val)
    attempts = 0

    print(f"\nI've picked a number between {min_val} and {max_val}.")
    print(f"You have {max_guesses} guesses. Good luck!\n")

    while attempts < max_guesses:
        guesses_left = max_guesses - attempts

        try:
            guess = int(input(f"Guess #{attempts + 1} ({guesses_left} left): "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess < min_val or guess > max_val:
            print(f"Out of range! Enter a number between {min_val} and {max_val}.")
            continue

        attempts += 1

        if guess == secret:
            print(f"\nCorrect! The number was {secret}.")
            print(f"You got it in {attempts} guess{'es' if attempts > 1 else ''}!")
            return True
        elif guess < secret:
            print(f"Too low! Go higher.")
        else:
            print(f"Too high! Go lower.")

        # Proximity hint
        diff = abs(secret - guess)
        if diff <= 5:
            print("(Very close!)")
        elif diff <= 15:
            print("(Getting warmer...)")

    print(f"\nOut of guesses! The number was {secret}. Better luck next time!")
    return False

def main():
    print("=" * 40)
    print("   Number Guessing Game")
    print("=" * 40)

    while True:
        play_game()
        again = input("\nPlay again? (yes/no): ").strip().lower()
        if again != "yes":
            print("Thanks for playing!")
            break

main()