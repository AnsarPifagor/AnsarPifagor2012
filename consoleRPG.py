import random 

class Hero() : 
    def __init__(self, name, hp, armor, weapon, atack_power) : 
        self.name = name 
        self.hp = hp
        self.armor = armor 
        self.weapon = weapon 
        self.atack_power = atack_power 

class Magican(Hero) :
    def Hello(self) : 
        print("Привет! Я колдун из Мистеричестрана. Меня зовут", self.name) 
    
    def atack(self, enemy) :
        print(self.name, "применяет магию на", enemy.name) 
        enemy.hp -= self.atack_power 
        if enemy.hp <= 0 :
            print(enemy.name, "Повержен") 
        else:
            print(enemy.name, "Ранен", enemy.hp) 
    
class Archer(Hero) :
    def Hello(self) : 
        print("Привет! Я лучник из края потерянного. Зови меня", self.name)  
    
    def atack(self, enemy) : 
        print(self.name, "натягивает тетеву и направляет стрелу на", enemy.name) 
        enemy.hp -= self.atack_power
        if enemy.hp <= 0 : 
            print(enemy.name, "Повержен") 
        else: 
            print(enemy.name, "Ранен", enemy.hp) 

class Swordsman(Hero) : 
    def Hello(self) : 
        print("Привет! Я Самурай из Теракараны. Моё имя", self.name) 

    def atack(self, enemy) :
        print(self.name, "готовится нанести удар по", enemy.name) 
        enemy.hp -= self.atack_power 
        if enemy.hp <= 0 : 
            print(enemy.name, "Повержен") 
        else: 
            print(enemy.name, "Ранен", enemy.hp) 

class Enemy() : 
    def __init__(enemy, name, hp, armor, weapon, atack_power) : 
        enemy.name = name 
        enemy.hp = hp
        enemy.armor = armor 
        enemy.weapon = weapon 
        enemy.atack_power = atack_power 

class Enemy_Magican(Enemy) : 
    def Hello(enemy) : 
        print("Мы сокрушим вас до гибили!", enemy.name) 

    def atack(enemy, self) :
        print(enemy.name, "применяет магию на", self.name) 
        self.hp -= enemy.atack_power 
        if self.hp <= 0 :
            print(self.name, "Повержен") 
        else:
            print(self.name, "Ранен", self.hp) 

class Enemy_Archer(Enemy) : 
    def Hello(enemy) : 
        print("Вы больше никогда не увидите солнечный свет!", enemy.name) 

    def atack(enemy, self) :
        print(enemy.name, "применяет магию на", self.name) 
        self.hp -= enemy.atack_power 
        if self.hp <= 0 :
            print(self.name, "Повержен") 
        else:
            print(self.name, "Ранен", self.hp)  

class Enemy_Swordsman(Enemy) : 
    def Hello(enemy) : 
        print("Вы не сможете победить! Там где есть свет - всегда будет существовать тьма!", enemy.name) 

    def atack(enemy, self) :
        print(enemy.name, "", self.name) 
        self.hp -= enemy.atack_power 
        if self.hp <= 0 :
            print(self.name, "Повержен") 
        else:
            print(self.name, "Ранен", self.hp)  

class Enemy_Boss(Enemy) : 
    def Hello(enemy) : 
        print("А удивлен что вы прошли так далеко и смогли до мееня добраться! Но дальше вы не сможете пройти!", enemy.name) 

    def atack(enemy, self) :
        print(enemy.name, "атакует", self.name, self.name, self.name)  
        self.hp -= enemy.atack_power 
        if self.hp <= 0 :
            print(self.name, "Повержен") 
        else:
            print(self.name, "Ранен", self.hp) 

character1 = Magican("Гриб", 100, 75, "Магичиский хрустальный шар", 67) 
character1.Hello() 

character2 = Archer("Гео", 150, 50, "Лук душ", 100) 
character2.Hello() 

character3 = Swordsman("Акино", 200, 90, "Катана", 35) 
character3.Hello() 

character4 = Enemy_Magican("Нокт", 167, 75, "Темный посох", 65) 
character4.Hello() 

character5 = Enemy_Archer("Гео", 150, 50, "Лук душ", 100) 
character5.Hello() 

character6 = Enemy_Swordsman("Акино", 200, 90, "Катана", 35) 
character6.Hello() 

character7 = Enemy_Boss("Зло", 500, 100, "Меч тмы", 150) 
character1.Hello() 

print('''ДЛобро пожаловать в лес Аброкалабрии! 
    Дальнейшая твоя судьба будет зависить от твоих действий! 
    Желаю удачи...''') 

finish = True 
while finish : 
    action = input("Выберите действие: 1-Идти вперед, 2-идти направо, 3- идти налево, 4-статистика персонажа, 5-выход из игры") 
    if action == "1" : 
        print("Вы идете вперед") 
        event = random.randit(1, 3) 
        if event == 1 : 
            print("Вы встретили врага!") 
            enemy = random.randit(1, 3) 
            if enemy == 1 : 
                character4.Hello() 
                while character1.hp > 0 and character4.hp > 0 : 
                    character1.atack(character4) 
                    if character4.hp > 0  : 
                        character4.atack(character1) 
                        if character1.hp <= 0 : 
                            print("GAME OVER") 
                            finish = False 
                            break 
                        if character4.hp <= 0 : 
                            print("Вы выйнрвли") 
                            break
            elif enemy == 2 : 
                character5.Hello() 
                while character2.hp > 0 and character5.hp > 0 : 
                    character2.atack(character5) 
                    if character5.hp > 0 :
                         character5.atack(character2) 
                    if character2.hp <= 0 : 
                                print("GAME OVER") 
                                finish = False 
                                break 
                    if character5.hp <= 0 : 
                                print("Вы выйнрвли") 
                                break 
            elif enemy == 3 : 
                character6.Hello() 
                while character3.hp > 0 and character6.hp > 0 : 
                    character3.atack(character6) 
                    if character6.hp > 0 : 
                        character6.atack(character3) 
                    if character3.hp <= 0 : 
                                print("GAME OVER") 
                                finish = False 
                                break 
                    if character6.hp <= 0 : 
                                print("Вы выйнрвли") 
                                break 
        elif event == 2 : 
            print("Вы ничего не встретили и продолжили путь")
        elif event == 3 :
            print("Вы нашли зелье здоровья и восстановили 20 здоровья") 
            character1.hp += 20 
            if character1.hp > 100 : 
                character1.hp = 100 
            character2.hp += 20 
            if character2.hp > 150 : 
                character2.hp = 150 
            character3.hp += 20 
            if character3.hp > 200 : 
                character3.hp = 200
    elif action == "2" : 
        print("Вы идете направо")
        event = random.randit(1, 3) 
        if event == 1 : 
            print("Вы встретили врага!") 
            enemy = random.randit(1, 3) 
            if enemy == 1 : 
                character4.Hello() 
                while character1.hp > 0 and character4.hp > 0 : 
                    character1.atack(character4) 
                    if character4.hp > 0  : 
                        character4.atack(character1) 
                        if character1.hp <= 0 : 
                            print("GAME OVER") 
                            finish = False 
                            break 
                        if character4.hp <= 0 : 
                            print("Вы выйнрвли") 
                            break
            elif enemy == 2 : 
                character5.Hello() 
                while character2.hp > 0 and character5.hp > 0 : 
                    character2.atack(character5) 
                    if character5.hp > 0 :
                         character5.atack(character2) 
                    if character2.hp <= 0 : 
                                print("GAME OVER") 
                                finish = False 
                                break 
                    if character5.hp <= 0 : 
                                print("Вы выйнрвли") 
                                break 
            elif enemy == 3 : 
                character6.Hello() 
                while character3.hp > 0 and character6.hp > 0 : 
                    character3.atack(character6) 
                    if character6.hp > 0 : 
                        character6.atack(character3) 
                    if character3.hp <= 0 : 
                                print("GAME OVER") 
                                finish = False 
                                break 
                    if character6.hp <= 0 : 
                                print("Вы выйнрвли") 
                                break 
        elif event == 2 : 
            print("Вы ничего не встретили и продолжили путь")
        elif event == 3 :
            print("Вы нашли зелье здоровья и восстановили 20 здоровья") 
            character1.hp += 20 
            if character1.hp > 100 : 
                character1.hp = 100 
            character2.hp += 20 
            if character2.hp > 150 : 
                character2.hp = 150 
            character3.hp += 20 
            if character3.hp > 200 : 
                character3.hp = 200 
    elif action == "3" : 
        print("Вы идете налево") 
        event = random.randit(1, 3) 
        if event == 1 : 
            print("Вы встретили врага!") 
            enemy = random.randit(1, 3) 
            if enemy == 1 : 
                character4.Hello() 
                while character1.hp > 0 and character4.hp > 0 : 
                    character1.atack(character4) 
                    if character4.hp > 0  : 
                        character4.atack(character1) 
                        if character1.hp <= 0 : 
                            print("GAME OVER") 
                            finish = False 
                            break 
                        if character4.hp <= 0 : 
                            print("Вы выйнрвли") 
                            break
            elif enemy == 2 : 
                character5.Hello() 
                while character2.hp > 0 and character5.hp > 0 : 
                    character2.atack(character5) 
                    if character5.hp > 0 :
                         character5.atack(character2) 
                    if character2.hp <= 0 : 
                                print("GAME OVER") 
                                finish = False 
                                break 
                    if character5.hp <= 0 : 
                                print("Вы выйнрвли") 
                                break 
            elif enemy == 3 : 
                character6.Hello() 
                while character3.hp > 0 and character6.hp > 0 : 
                    character3.atack(character6) 
                    if character6.hp > 0 : 
                        character6.atack(character3) 
                    if character3.hp <= 0 : 
                                print("GAME OVER") 
                                finish = False 
                                break 
                    if character6.hp <= 0 : 
                                print("Вы выйнрвли") 
                                break 
        elif event == 2 : 
            print("Вы ничего не встретили и продолжили путь") 
        elif event == 3 :
            print("Вы нашли зелье здоровья и восстановили 20 здоровья") 
            character1.hp += 20 
            if character1.hp > 100 : 
                character1.hp = 100 
            character2.hp += 20 
            if character2.hp > 150 : 
                character2.hp = 150 
            character3.hp += 20 
            if character3.hp > 200 : 
                character3.hp = 200 
    elif action == "4" : 
        print("Статистика персонажа:") 
        print(character1.name, "Здоровье:", character1.hp, "Броня:", character1.armor, "Оружие:", character1.weapon, "Сила атаки:", character1.atack_power) 
        print(character2.name, "Здоровье:", character2.hp, "Броня:", character2.armor, "Оружие:", character2.weapon, "Сила атаки:", character2.atack_power) 
        print(character3.name, "Здоровье:", character3.hp, "Броня:", character3.armor, "Оружие:", character3.weapon, "Сила атаки:", character3.atack_power) 
    elif action == "5" : 
        print("Выход из игры") 
        finish = False 
    else: 
        print("Такого действия нет") 
    if character1.hp <= 0 and character2.hp <= 0 and character3.hp <= 0 : 
        print("GAME OVER") 
        finish = False 
        break
    if character4.hp <= 0 and character5.hp <= 0 and character6.hp <= 0 :
        print("Поздравляю! Вы прошли игру!") 
        finish = False 
        break
    if character7.hp <= 0 : 
        print("Поздравляю! Вы победили босса и прошли игру!") 
        finish = False 
        break
    