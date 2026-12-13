import random

words = ["python", "laptop", "coding", "github", "intern"]
word = random.choice(words)
guessed = []
wrong = 0

print("Welcome to Hangman!")

while wrong < 6:
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "
    print("\nWord:", display)

    if "_" not in display:
        print("You won!")
        break

    guess = input("Guess a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter.")
    elif guess in guessed:
        print("You already guessed that.")
    else:
        guessed.append(guess)
        if guess in word:
            print("Correct!")
        else:
            wrong += 1
            print("Wrong! Chances left:", 6 - wrong)

if wrong == 6:
    print("You lost! The word was:", word)
