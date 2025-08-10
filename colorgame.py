import random

def play_game():
    color = ['Red', 'White', 'Blue']

    while True:
        balance = int(input("Enter your starting Gcash balance (max 1500): "))
        if 0 < balance <= 1500:
            break
        else:
            print("Invalid amount! Please enter between 1 and 1500.")

    while True:
        print("\nR - Red \nW - White\nB - Blue\nX - Quit")
        choice = input("Your Choice: ").strip().upper()

        if choice == 'X':
            print("Goodbye!")
            break

        if choice not in ['R', 'W', 'B']:
            print("Invalid choice.")
            continue

        user_color = {'R': 'Red', 'W': 'White', 'B': 'Blue'}[choice]
        comp_color = random.choice(color)

        print("Computer chose:", comp_color)

        if user_color == comp_color:
            print("You WIN! +110 coins")
            balance += 110
        else:
            print("You lose. -100 coins")
            balance -= 100

        print("Your Gcash balance:", balance)

       
        if balance <= 0:
            print("You are bankrupt! Game over.")
            break

        again = input("Play again? (Y/N): ").strip().upper()
        if again != 'Y':
            print("Thanks for playing!")
            break

play_game()