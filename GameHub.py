#Rock-Paper-Scissors

import random

def rps(user):

    round_num = 1

    print("----------Welcome to Rock-Paper-scissors----------")

    choices = ["scissors" , "rock" , "paper"]

    user_score = 0
    comp_score = 0

    while True:
        
        computer_choice = random.choice(choices)


        user_choice = input("User's choice is: ").lower()
        
        print("Computer's choice is: ",computer_choice)


        if user_choice in ["r", "rock"]:
           user_choice = "rock"
        elif user_choice in ["p", "paper"]:
           user_choice = "paper"
        elif user_choice in ["s", "scissors"]:
           user_choice = "scissors"
        else:
          print("Invalid Choice!")
          continue



        if computer_choice == user_choice:
            print("It's a tie!")

        elif computer_choice == "scissors" and user_choice == "rock" or \
             computer_choice == "rock" and user_choice == "paper" or \
             computer_choice == "paper" and user_choice == "scissors":
            print("Congratulations! You Won.")
            user_score += 1
            print("Your Score:", user_score)

        else:
            print("Oops! The Computer Won.")
            comp_score += 1
            print("Computer's score:", comp_score)

      
        choice = input("\nPlay again or go to home page? (play/home): ").lower()
        if choice == "home":
            break
        else:
            round_num += 1

         
        
 
#Hangman

import random

def hangman(user):
    round_num = 1
    print("----------Welcome to Hangman----------")
    choice_words = ['python', 'computer', 'pretest', 'hardware', 'software', 'memory', 'programming']

    while True:  
     word = random.choice(choice_words)          
     display = ["_"] * len(word)                 
     lives = 5                                  
     Score = 0                                   

     print(f"\n--- Round {round_num} ---")
     print(" ".join(display))

     while lives > 0:
       guess = input("Enter a letter: ").lower()

       if not guess.isalpha():
           print("Enter a valid single letter.")
           continue

       if guess in word:
           count = 0
           for idx, letter in enumerate(word):
               if letter == guess and display[idx] == "_":
                   display[idx] = guess
                   count += 1
           if count > 0:
               Score += count
               print(f"Good guess! {count} letter(s) revealed.")
           else:
               print("You already revealed this letter.")
       else:
           lives -= 1
           print(f"Wrong guess! Lives left: {lives}")
           cont = input("Do you want to continue? (yes/no): ").lower()
           if cont != "yes":
              break
      
       print("Current word:", " ".join(display))

       if "_" not in display:  
           print(f"\nCongratulations! You guessed the word '{word}'!")
           print(f"Total Score: {Score}\nLives left: {lives}")
           break
     choice = input("\nPlay another round or go to home page? (play/home): ").lower()
     if choice == "home":
       break
     round_num += 1


  


#TIC-TAC-TOE

import random

def tic_tac_toe(user):
    
    round_num = 1
    
    print("----------Welcome to Tic-Tac-Toe----------")

    board = [" "] * 9

    def print_board():
      print()
      print(board[0], "|", board[1], "|", board[2])
      print("--+---+--")
      print(board[3], "|", board[4], "|", board[5])
      print("--+---+--")
      print(board[6], "|", board[7], "|", board[8])
      print()

    def valid_choice(player):
      valid = [(0,4,8) , (0,1,2) , (2,4,6) , (0,3,6),
            (1,4,7) , (2,5,8) , (3,4,5) , (6,7,8)]
      for a,b,c in valid:
        if board[a] == board[b] == board[c] == player:
          return True
      return False

    Computer = "X"
    User1 = "O"

    while True:
      print_board()

      pos = int(input("Enter position (0-8): "))
      if board[pos] != " ":
         print("That spot is taken.")
         continue
      board[pos] = User1

      if valid_choice(User1):
         print_board()
         print("Hurray! You Won!")
         break
      empty = []
      for i in range(9):
        if board[i] == " ":
         empty.append(i)
      if not empty:
         print_board()
         print("It's a draw.")
         break

      c = random.choice(empty)
      board[c] = Computer
      print("Computer chose:", c)

      if valid_choice(Computer):
         print_board()
         print("Computer wins!")
         choice = input("\nPlay another round or go to home page? (play/home): ").lower()
         if choice == "home":
          break
         round_num += 1
        
      

def game_hub(user):
    while True:
        print("\n==============================")
        print("🎉 WELCOME TO GAME HUB 🎉")
        print("==============================")
        print("Choose a game:")
        print("1. Rock-Paper-scissorss")
        print("2. Hangman")
        print("3. Tic-Tac-Toe")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":
            rps(user)
        elif choice == "2":
            hangman(user)
        elif choice == "3":
            tic_tac_toe(user)
        elif choice == "4":
            print("\nThanks for playing! Goodbye 👋")
            break
        else:
            print("Invalid choice. Try again.")

start = input("Let's start the game (yes/no):  ").lower()
if start == "yes":
 game_hub(start)
elif start == "no":
   print("--------------Goodbye👋-------------")
else: 
   print("Please choose yes/no..")
        
