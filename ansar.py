print('Hello! In this universe you are a last survivor.') 
print('All of your friends, famaly and the whole world died \n at the hands of pepople who arrived from another multiverse,your brother \n was killed saving you and you planned revenge.')
answer = input('Pls choose your fate press 1 or 2')
if answer=="1" :
    print("Now you are wallking through a giant tunnel. \n After a while you saw the exit,but somthing strange come out frome there. \n You see and understand that this creature wants to attack you...")
    answer1 = input("Pls choose what you want to do. Press 1 if you want to run away or press 2 if you want to fight with this creature")
    if answer1=="1" :
        print('You runned away but you couldnt find anither exit and you died of hunger')
        print('GAME OVER')
    if answer1=="2" :
        print('You fought with this creature and you won. \n After that you fought with many other creatures and won them all. \n After that battle you lost many HP bur after a while you found a medkit.')
    answer2 = input('Pls choose what you want to do. Press 1 if you want to use medkit or press 2 if you want to save it for later')
    if answer2=="1" :
        print('You used medkit and now you have full HP. \n After you found a car and tried to escape but this car blow up and you lost all of your HP.')
        print('GAME OVER')
    if answer2=="2" :
        print('You saved medkit for later and after a while you find a spaceship. \n You entered the spaceship and some aliens wanted to kill you, but you found a blaster and won this battle because in past you was a sniper. \n After the batlle your HP was in critical damage and you used medkit. \n Now your HP is full and you escaped from that island.')
        print('Congratulations, you won!')
if answer=="2" :
    print('After a while You choosed to be an Alien than to die.') 