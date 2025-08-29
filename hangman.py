import random

def hangman(words: list, lives: int, tries: set):
    print("Welcome to the martial arts hangman game!")
    input("Press any key to continue ... ")

    selected_word = random_word(words).lower()
    word_letters = set(selected_word.replace(" ", ""))  

    while lives > 0 and word_letters:
        display_word(selected_word, tries)
        guess = input("Guess a letter: ").strip().lower()

        if not guess.isalpha() or len(guess) != 1:
            print("Please enter a single letter.\n")
            continue

        if guess in tries:
            print("You already guessed that letter.\n")
            continue

        tries.add(guess)
        if guess in word_letters:
            print("Correct guess!\n")
            word_letters.remove(guess)
        else:
            lives -= 1
            print(f"Wrong guess. Lives remaining: {lives}\n")


    if not word_letters:
        print(f"Congratulations! You guessed the word '{selected_word}'.")
    else:
        print(f"Game over. The word was '{selected_word}'.")

def display_word(word: str, tries: set):
    display = " ".join([letter if letter == " " or letter in tries else "_" for letter in word])
    print(f"Word: {display}")

def random_word(words: list) -> str:
    return random.choice(words)
