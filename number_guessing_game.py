import random

def play_game():
    print("\n🎯 Welcome to the Number Guessing Game!")
    # Difficulty selection
    print("\nSelect Difficulty Level:")
    print("1. Easy (1–50)")
    print("2. Medium (1–100)")
    print("3. Hard (1–200)")
    choice = input("Enter your choice (1/2/3): ")

    if choice == '1':
        max_num = 50
    elif choice == '2':
        max_num = 100
    elif choice == '3':
        max_num = 200
    else:
        print("Invalid choice! Defaulting to Medium.")
        max_num = 100

    number = random.randint(1, max_num)
    attempts = 0
    print(f"\nI have selected a number between 1 and {max_num}. Try to guess it!")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < number:
                print("📉 Too low!")
            elif guess > number:
                print("📈 Too high!")
            else:
                print(f"🎉 Correct! You guessed it in {attempts} attempts.")
                break
        except ValueError:
            print("⚠️ Please enter a valid number.")

# Main loop
while True:
    play_game()
    again = input("\nDo you want to play again? (yes/no): ").lower()
    if again != 'yes':
        print("👋 Thanks for playing!")
        break
