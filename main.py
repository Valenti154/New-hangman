import random

HANGMAN: list[str] = [
    r"""
       ------
       |    |
       |
       |
       |
       |
    --------
    """,
    r"""
       ------
       |    |
       |    O
       |
       |
       |
    --------
    """,
    r"""
       ------
       |    |
       |    O
       |    |
       |
       |
    --------
    """,
    r"""
       ------
       |    |
       |    O
       |   /|
       |
       |
    --------
    """,
    r"""
       ------
       |    |
       |    O
       |   /|\
       |
       |
    --------
    """,
    r"""
       ------
       |    |
       |    O
       |   /|\
       |    |
       |
    --------
    """,
    r"""
       ------
       |    |
       |    O
       |   /|\
       |    |
       |   /
    --------
    """,
    r"""
       ------
       |    |
       |    O
       |   /|\
       |    |
       |   / \
    --------
    """,
    r"""
       ------
       |    |
       |   \O
       |   /|\
       |    |
       |   / \
    --------
    """,
    r"""
       ------
       |    |
       |   \O/
       |   /|\
       |    |
       |   / \
    --------
    """,
    r"""
       ------
       |    |
       |   \O/
       |   /|\
       |    |
       |  _/ \_
    --------
    """,
]

WORDS: list[str] = [
    "python", "programming", "computer", "keyboard", "monitor",
    "developer", "algorithm", "function", "variable", "terminal",
    "string", "integer", "boolean", "browser", "network"
]

MAX_ERRORS: int = len(HANGMAN) - 1  # 10

def choose_word(word_list: list[str]) -> str:
    return random.choice(word_list).lower()

def display_word(word: str, guessed_letters: set[str]) -> str:
    parts = [(ch if ch in guessed_letters else "_") for ch in word]
    return " ".join(parts)

def play_game() -> None:
    word_to_guess: str = choose_word(WORDS)
    guessed_letters: set[str] = set()
    wrong_letters: set[str] = set()
    lives: int = MAX_ERRORS

    print("Sveiki atvykę į „Kartuvių“ žaidimą!")
    print(f"Turite {lives} bandymų. Sėkmės!\n")

    while lives > 0:
        incorrect_guesses = MAX_ERRORS - lives
        print(HANGMAN[incorrect_guesses])

        current_display = display_word(word_to_guess, guessed_letters)
        print(f"\nŽodis: {current_display}")
        print(f"Teisingos raidės: {', '.join(sorted(guessed_letters)) or '—'}")
        print(f"Neteisingos raidės: {', '.join(sorted(wrong_letters)) or '—'}")
        print(f"Likę bandymai: {lives}")

        guess: str = input("\nĮveskite raidę ARBA visą žodį: ").lower().strip()

        if not guess.isalpha():
            print("Prašome įvesti tik raides (be skaičių ir simbolių).")
            continue

        # Atspėti visą žodį
        if len(guess) > 1:
            # Vartotojas bando atspėti visą žodį iš karto
            if guess == word_to_guess:
                print("\nPuiku! Atspėjote visą žodį!")
                print(HANGMAN[incorrect_guesses])
                print(f"Sveikiname! Žodis: {word_to_guess}\n")
                break
            else:
                print("Deja, neteisingas žodis. Minus vienas bandymas.")
                lives -= 1
                continue

        # Klasikinė logika vienai raidei
        if guess in guessed_letters or guess in wrong_letters:
            print(f"Raidę „{guess}“ jau bandėte. Pabandykite kitą.")
            continue

        if guess in word_to_guess:
            print(f"Puiku! Žodyje yra raidė „{guess}“.")
            guessed_letters.add(guess)
        else:
            print(f"Deja, raidės „{guess}“ žodyje nėra.")
            wrong_letters.add(guess)
            lives -= 1

        if set(word_to_guess) <= guessed_letters:
            incorrect_guesses = MAX_ERRORS - lives
            print(HANGMAN[incorrect_guesses])
            print(f"\nSveikiname! Atspėjote žodį: {word_to_guess}\n")
            break
    else:
        incorrect_guesses = MAX_ERRORS - lives
        print(HANGMAN[incorrect_guesses])
        print(f"\nDeja, bandymai baigėsi. Žodis buvo: {word_to_guess}\n")

def ask_play_again() -> bool:
    while True:
        choice = input("Ar nori žaisti dar kartą? (taip/ne): ").lower().strip()
        if choice == "taip":
            return True
        if choice == "ne":
            print("Ačiū, kad žaidėte! Iki!")
            return False
        print("Prašome įvesti „taip“ arba „ne“.")

if __name__ == "__main__":
    try:
        while True:
            play_game()
            if ask_play_again():
                continue
            else:
                break
    except KeyboardInterrupt:
        print("\nŽaidimas nutrauktas. Iki!")