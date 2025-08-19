import random

lives = 6
word_list = ["Iceberg", "Baboon", "Dessert", "Cocoon", "Chameleon"]

print(''' _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                      
                   |___/                       ''')

HANGMANPICS = ['''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']

# Convert chosen word to lowercase for consistent matching
chosen_word = random.choice(word_list).lower()
word_len = len(chosen_word)
display = "_" * word_len

print("Word to guess : " + display)

game_over = False
correct_letters = []

while not game_over:
    print(f"\n******************** YOU HAVE {lives} LIVES LEFT *********************")
    print(HANGMANPICS[6 - lives])  # Show the hangman drawing

    guess = input("Guess a letter: ").lower()

    if guess in correct_letters:
        print(f"You have already guessed '{guess}'. Try another letter.")
        continue

    correct_letters.append(guess)
    new_display = ""

    for letter in chosen_word:
        if letter in correct_letters:
            new_display += letter
        else:
            new_display += "_"

    if guess not in chosen_word:
        lives -= 1
        print(f"You guessed '{guess}', that's not in the word. You lose a life.")

    display = new_display
    print("Word to guess : " + display)

    if "_" not in display:
        game_over = True
        print("******************* YOU WIN! *******************")
    elif lives == 0:
        game_over = True
        print(HANGMANPICS[6])
        print(f"The word was: {chosen_word}")
        print("******************* YOU LOSE! ******************")
