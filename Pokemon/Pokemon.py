import random
from Move import *
class Pokemon:
    def __init__(self, name, species, element, weakness, resistances, immunities, moveSet):
         self.health = random.randint(115, 150)
         self.attack = random.randint(80, 115)
         self.defense = random.randint(80, 115)
         self.speed = random.randint(80, 115)
         self.name = name
         self.species = species
         self.element = element
         self.weakness = weakness
         self.resistances = resistances
         self.immunities = immunities
         self.moveSet = moveSet

    def calculateDamage(self, move, attack, opponent):
        STAB = move.STAB
        if move.element in self.weakness:
            print("%s used %s... \n It's super effective!" %(opponent, move.name))
            typeEffect = 2.0
        elif move.element in self.resistances:
            print("%s used %s... \n It's not very effective..." %(opponent, move.name))
            typeEffect = 0.5
        elif move.element in self.immunities:
            print("%s used %s... \n It's doesn't affect %s." %(opponent, move.name, self.name))
            typeEffect = 0.0
        else:
            print("%s used %s." % (opponent, move.name))
            typeEffect = 1.0

        randMod = random.uniform(0.85, 1.0)
        crit = random.randint(1, 2)
        atkMod = STAB * typeEffect * crit * randMod

        defense = self.defense
        # 50 is the level of the pokemon, not implemented so using a generic base value
        damage = (((2*50+10)/250) * (attack/defense) * move.basePower + 2) * atkMod

        self.health -= damage

        if self.health <= 0:
            self.health = 0

class Bulbasaur(Pokemon):
     def __init__(self, name):
         Pokemon.__init__(self, name, "Bulbasaur", "Grass", "Fire",
        ["Grass", "Water"],
        [],
        [Tackle("Grass"), VineWhip("Grass")])
class Charmander(Pokemon):
     def __init__(self, name):
         Pokemon.__init__(self, name, "Charmander", "Fire", "Water",
        ["Fire", "Grass"],
        [],
        [Scratch("Fire"), Ember("Fire")])
class Squirtle(Pokemon):
     def __init__(self, name):
         Pokemon.__init__(self, name, "Squirtle", "Water", "Grass",
        ["Water", "Fire"],
        [],
        [Tackle("Water"), WaterGun("Water")])

class Bidoof(Pokemon):
    def __init__(self, name):
        Pokemon.__init__(self, name, "Beaver", "Normal", "Fighting",
        [],
        ["Ghost"],
        [Tackle("Normal"), Headbutt("Normal")])
