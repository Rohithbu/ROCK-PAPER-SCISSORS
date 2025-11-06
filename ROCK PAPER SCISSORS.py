import random

emojis={"r":"🪨","p":"📄","s":"✂️"}
choices=("r","p","s")

while True:
    user_choice=input("ROCK PAPER or SCISSORS (r/p/s)").lower()
    if user_choice not in choices:
        print("INVALID CHOICE")
        continue
    
    computer_choice=random.choice(choices)
    
    print(f"user choice :{emojis[user_choice]}")
    print(f"computer choice :{emojis[computer_choice]}")


    if user_choice==computer_choice:
        print("IT'S DRAW")
    elif ((user_choice=="r" and computer_choice=="s") or 
     (user_choice=="p" and computer_choice=="r") or 
     (user_choice=="s" and computer_choice=="p")):
       print("USER WINS")
    else:
        print("COMPUTER WINS")
    should_continue=input("continue? (y/n)").lower()
    continue
    if should_continue!="n":
        break