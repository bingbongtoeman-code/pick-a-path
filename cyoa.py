print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
if input("You see two doors, one of flame, one of light. Which do you pick, left or right? ").lower() == "left":
    print("A mysterious shadowy figure named Dante drags you through the flames. Game over.")
else:
    print("You make your way through the bright door, leading you above the clouds.")
    if input("A path in the clouds forks, one leading below the clouds, one leading above. Do you descend or ascend? ").lower() == "ascend":
        print("A stray lightning bolt strikes you. Game over.")
    else:
        if input("You make your way through the fluffy white clouds, eventually coming across three odd doors: yellow, red, and blue. Which do you choose? ").lower() == "yellow":
            print("Walking through the yellow door, you stumble into a room with a treasure chest full of gold! You win!")
        else:
            print("The clouds before your feet suddenly disappear, leaving you to fall to your unfortunate death. Game over.")
