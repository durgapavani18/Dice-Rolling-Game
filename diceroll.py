import random
game_over = True
def dice_roll(sides):
        if sides<1:
            return "Invalid number of sides"
        elif sides==1:
            return 1
        else:
            return random.randint(1, sides)
while game_over:
    user_input = input("Do you wanna to roll a die? (yes/no): ").strip().lower()
    if user_input == 'yes':
        sides = int(input("Enter the number of sides on the die: "))
        result = dice_roll(sides)
        print(f"You rolled a {result}")
    elif user_input == 'no':
        game_over = False
        print("Thanks for playing!")
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")

