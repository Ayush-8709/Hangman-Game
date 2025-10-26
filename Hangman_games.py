import random
import hangman_str
lives=6
list=["apple","ball","cake","dog","elephant","fuckyou","gian","horse","image","joker","kurkure","longitude","motherland","newzeland","octupus","pokemon","queer"]
word=random.choice(list)

length=len(word)

print("Let's Play Hangman Games\nYou have only 6 lives to guess so choose wisely.GOOD LUCK!!")

hidden_word=[]
for i in range(length):
    hidden_word.append("_")
print(hidden_word)


game_over=False
while not game_over:
    guess_letter=input("Enter a letter you want to guess: ").lower()
    for position in range(length):
        letter=word[position]
        if letter==guess_letter:
            hidden_word[position]=guess_letter
    print(hidden_word)
    
    if guess_letter not in word:
        lives=lives-1
        print(f"You guessed {guess_letter} that not present in the word.So you lose a life . You only have now {lives} lives left")
        print(hangman_str.photo[lives])
        if lives==0:
            game_over=True
            print(F"You Lose AND Your hangman is die")
    
    if "_" not in hidden_word:
        game_over=True
        print("You Win")
    