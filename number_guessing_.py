import random

best_score = None

while True:
    print("\n--- NUMBER GUESSING GAME ---")
    print("1. Easy (1-10)")
    print("2. Medium (1-50)")
    print("3. Hard (1-100)")

    # Difficulty input handling
    try:
        level = int(input("Choose difficulty (1/2/3): "))
    except ValueError:
        print(" Please enter only numbers!")
        continue

    if level == 1:
        limit = 10
    elif level == 2:
        limit = 50
    elif level == 3:
        limit = 100
    else:
        print(" Invalid choice! Select 1, 2 or 3.")
        continue

    number = random.randint(1, limit)
    attempts = 0

    print(f"\nGuess number between 1 to {limit}")

    while True:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Enter only number!")
            continue

        if guess < 1 or guess > limit:
            print(f"⚠️ Number must be between 1 and {limit}")
            continue

        attempts += 1

        if guess > number:
            print("Too high ⬆")
        elif guess < number:
            print("Too low ⬇")
        else:
            print("Correct! ")
            print("Attempts:", attempts)

            if best_score is None or attempts < best_score:
                best_score = attempts
                print(" New Best Score!")

            print("Best Score:", best_score)
            break

    # Replay handling
    play = input("Play again? (y/n): ").lower()

    if play not in ['y', 'n']:
        print("⚠️ Invalid input! Assuming NO.")
        break

    if play == 'n':
        print("Thanks for playing ")
        break
