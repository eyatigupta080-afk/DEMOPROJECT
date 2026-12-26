'''
1 for snake
-1 for water
0 for gun
'''
import random
computer=random.choice([-1, 0, 1])

youstr=input("enter your choice:")
youdict={"s":1,"w":-1,"g":0}
reversedict={1:"snake",-1:"water",0:"gun"}
you=youdict[youstr]

print(f"computer chose {reversedict[computer]}\nyou chose {reversedict[you]}")

if(computer==you):
    print("draw")
    
if((computer-you)==-2 or (computer-you)==1):
    print("you won the game")
else:
    print("you lose the game")