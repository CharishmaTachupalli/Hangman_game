import random
import hangman_stages

print("Welcome to the hangman game!")
words=["python", "java", "javascript", "hangman", "programming", "developer"]
word=random.choice(words)
attempts = 6
guesses= []
for i in word:
    guesses.append("_")
print(guesses)

while attempts >0 or '_' not in guesses:
    guess_a_letter= input(f"guess a letter ,you have only {attempts} attempts!\n").lower()
    for  i in  range(len(word)):
        if guess_a_letter == word[i]:
            print("You have guessed correctly!\n")
            guesses[i] = guess_a_letter
    print(guesses)
    if guess_a_letter not in word:
        print("you lose a life !")
        attempts-=1
        print(hangman_stages.stages[attempts])
        if attempts==0:
            print("You Lose the game.")
    if '_' not in guesses:
        print("You Win...")
        
            
        



