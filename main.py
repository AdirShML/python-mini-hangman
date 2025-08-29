from hangman import hangman

def main():
    LIST_OF_WORDS = [
        "judo",
        "karate",
        "mma",
        "boxing",
        "kickboxing",
        "muay thai"
    ]
    lives = 6
    guesses = set()
    hangman(LIST_OF_WORDS, lives, guesses)

if __name__ == "__main__":
    main()
