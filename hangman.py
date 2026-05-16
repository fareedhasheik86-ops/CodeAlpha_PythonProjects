import random
words = ["apple","tiger","pizza","queen","music"]
secret_word = random.choice(words)
guessed_letters=[]
attempts=6
print("Welcome to Hangman Game")
while attempts > 0:
    display_word =""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word +=letter+" "
        else:
            display_word+="_"
    print("/nWord:",display_word)
    if"_"not in display_word:
       print("you won!")
       break
    guess = input("guess a letter:").lower()
    if guess in secret_word:
        print("Correct guess!")
        guessed_letters.append(guess)
    else:
        attempts-=1
        print("Wrong Guess!")
        print("Attempts left:",attempts)
    if attempts == 0:
        print("Game Over!")
        print("The word was:",secret_word)