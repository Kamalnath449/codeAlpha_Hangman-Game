import random

# List of 5 predefined words
words = ["apple", "banana", "grapes", "orange", "mango"]

# Randomly choose a word from the list
word = random.choice(words)
guessed_letters = []
attempts = 6  # Number of incorrect guesses allowed

print(" Welcome to Hangman Game!")
print("Guess the word, one letter at a time. You can also guess the full word.")

# Create a display version of the word with underscores
display = ["_"] * len(word)

while attempts > 0 and "_" in display:
    print("\nWord:", " ".join(display))
    print(f"Incorrect attempts left: {attempts}")
    if guessed_letters:
        print("Guessed letters:", " ".join(sorted(guessed_letters)))
    
    guess = input("Enter a letter or guess the full word: ").lower().strip()

    # Input validation & handling full-word guess
    if not guess.isalpha():
        print(" Please enter alphabetic characters only.")
        continue

    if len(guess) == 1:
        if guess in guessed_letters:
            print(" You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        # Check if guessed letter is in the word
        if guess in word:
            print(" Good guess!")
            # Reveal all occurrences of the guessed letter
            for i, ch in enumerate(word):
                if ch == guess:
                    display[i] = guess
        else:
            print(" Wrong guess!")
            attempts -= 1
    else:
        # Full-word guess
        if guess == word:
            display = list(word)
            break
        else:
            print(" Wrong word!")
            attempts -= 1

# Check win/lose condition
if "_" not in display:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nOut of attempts! The correct word was:", word)