import random

# Function to start the number guessing game
def number_guessing_game():
    print("Welcome to the Number Guessing Game!")
    print("I have selected a number between 1 and 100. Try to guess it!")

    # The computer randomly selects a number between 1 and 100
    number_to_guess = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            # Get the player's guess
            player_guess = int(input("Enter your guess: "))
            attempts += 1

            # Check if the guess is correct or not
            if player_guess < number_to_guess:
                print("Too Low! Try again.")
            elif player_guess > number_to_guess:
                print("Too High! Try again.")
            else:
                print(f"Correct! You've guessed the number in {attempts} attempts.")
                break
        except ValueError:
            print("Please enter a valid number!")

# Main function to run the game
def main():
    while True:
        number_guessing_game()

        # Ask if the player wants to play again
        play_again = input("Do you want to play again? (y/n): ").lower()
        if play_again != 'y':
            print("Thanks for playing! Goodbye!")
            break

if __name__ == "__main__":
    main()


