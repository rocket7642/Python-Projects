class Move():
     def __init__(self, name, element, basePower, pokeType):
         self.name = name
         self.element = element
         self.basePower = basePower
         if (self.element == pokeType):
             self.STAB = 1.5
         else:
             self.STAB = 1.0

class Tackle(Move):
     def __init__(self, pokeType):
         Move.__init__(self, "Tackle", "Normal", 50, pokeType)
class Scratch(Move):
     def __init__(self, pokeType):
         Move.__init__(self, "Scratch", "Normal", 40, pokeType)
class VineWhip(Move):
     def __init__(self, pokeType):
         Move.__init__(self, "Vine Whip", "Grass", 45, pokeType)
class Ember(Move):
     def __init__(self, pokeType):
         Move.__init__(self, "Ember", "Fire", 40, pokeType)
class WaterGun(Move):
     def __init__(self, pokeType):
         Move.__init__(self, "Water Gun", "Water", 40, pokeType)

class Headbutt(Move):
    def __init__(self, pokeType):
        Move.__init__(self, "Headbutt", "Normal", 70, pokeType)