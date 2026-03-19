import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
image = [rock, paper, scissors]

User_choices = int(input("What do you choose? Type 0 for Rock, 1 for Paper, 2 for Scissors:\n "))
if User_choices >=0 and User_choices <=2:
    print(image[User_choices])
if User_choices >= 3 or User_choices < 0:
    print("You gave an invalid input. You lose!")
    exit()


Computer_choices = random.randint(0,2)
print("Computer chose:")
print(image[Computer_choices])


if User_choices == Computer_choices:
    print("Its a draw!!")
elif User_choices == 0 and Computer_choices == 2:
    print("You win!!")
elif User_choices == 1 and Computer_choices == 0:
    print("You win!!")
elif User_choices == 2 and Computer_choices == 1:
    print("You win!!")
elif User_choices == 0 and Computer_choices == 1:
    print("You lose!!")
elif User_choices == 1 and Computer_choices == 2:
    print("You lose!!")
elif User_choices == 2 and Computer_choices == 0:
    print("You lose!!")


