# score - loop - random numbers

from random import randint as rint

score = 0
lvl = 1
chances = 3

def random_number(level):
      return rint(1, level * 10)

def guess_number(target, num):
      global score
      if num > target:
            print("Too high!")
            if score > 0:
                  score -= 2
      elif num < target: 
            print("Too low!")
            if score > 0:
                  score -= 2
      else:
            print("You guessed it right!")
            score += 5
            game_won()

def game_won():
      global lvl, chances
      lvl += 1
      chances = (2 * lvl) + 1
      print(f"You won! Your score is now {score}. Level up! Now at level {lvl}")
      game()

def game():
      global chances
      target = random_number(lvl)
      print(f"Level {lvl}: 1 to {lvl * 10}\nChances: {chances}")

      while chances > 0:
            n = int(input("Enter your guess: "))
            guess_number(target, n)
            chances -= 1
            print(f"Chanecs left: {chances}") 

      if chances == 0:
            print("You lost....")
            main()



def main():
      global score, lvl, chances
      score = 0
      lvl = 1
      chances = 3
      yn = input("Want to play? (y/n): ")
      if yn.lower() == "y":
            print("The rules are simple")
            print("-> You start at level 1. The number will be between 1 and 10, like usual")
            print("-> You have 3 chances to guess the right number")
            print("-> If you guess right, you get one point and the game gets difficult")
            print("\nCorrect Guess: +5\nWrong Guess: -2\n")
            print("There are more levels.... Good luck!")
            game()
      else:
            print("Ok, maybe next time")
            exit() 

main()