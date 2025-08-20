#******************* Task2- Guess the Number Game *********************

import random

# --- Game Instructions ---
print("🎮 Welcome to the Guess the Number Game!!!")
print("🤔 I have selected a number between 1️ and 100.")
print("🎯 Your goal is to guess it in as few attempts as possible.")
print("⬆️⬇️  After each guess, I will tell you if the number is higher or lower.")
print("--------------------------------------------------")

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)
attempts = 0
guessed = False

# --- Game Loop ---
while not guessed:
    try:
        guess = int(input("👉 Enter your guess (1-100): "))
        attempts += 1

        if guess < 1 or guess > 100:
            print("⚠️ Please enter a number within the range 1️ to 100.")
        elif guess < secret_number:
            print("⬆️  Too low! Try a higher number.")
        elif guess > secret_number:
            print("⬇️  Too high! Try a lower number.")
        else:
            guessed = True
            print(f"🎉 Congratulations! 🏆 You guessed the number in {attempts} attempts. ")
    except ValueError:
        print("❌ Invalid input! Please enter a valid number 🔢.")

print("🙏 Thanks for playing!!! 👋")