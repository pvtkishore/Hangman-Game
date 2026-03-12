def hangman():
    word =input()
    guessed_letters = []
    attempts =len(word)

    print("Welcome to Hangman Game!")

    while attempts > 0:
        display = ""

        for i in word:
            if i in guessed_letters:
                display += i + " "
            else:
                display += "_ "

        print("\nWord:", display)

        if "_" not in display:
            print("Congratulations! You guessed the word.")
            break

        guess = input("Guess a letter: ").lower()

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess not in word:
            attempts -= 1
            print("Wrong guess! Attempts left:", attempts)

    if attempts == 0:
        print("Game Over! The word was:", word)

hangman()