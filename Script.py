#not ready
import random

class Character():
    def __init__(self, leben, name):
        self.leben = leben
        self.name = name
        self.essen = 3  

    def attack_p(self, target):  
        damage = random.randint(20, 25)
        target.leben -= damage  

    def defend_takeDamage(self, target):  
        damage = random.randint(20, 25)
        if secim == 2:
            smallerDamage = damage - 19
            target.leben -= smallerDamage
        else:
            target.leben -= damage

Player = Character(name="Player", leben=100)
