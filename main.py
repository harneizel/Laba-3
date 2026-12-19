class Game:
    status = None

    def __new__(cls):
        if cls.status is None:
            cls.status = super().__new__(cls)
        return cls.status

class Archer:
    def attack(self):
        print('лучник стреляет')
class Warrior:
    def attack(self):
        print('воин атакует')

class UFactory:
    def createU(self):
        pass
    def attack(self):
        unit = self.createU()
        unit.attack()
class ArcherFactory(UFactory):
    def createU(self):
        return Archer()
class WarriorFactory(UFactory):
    def createU(self):
        return Warrior()

class Sword:
    def __init__(self, race):
        self.race = race
class Shield:
    def __init__(self, race):
        self.race = race

class ArmyFactory:
    def createSword(self):
        pass
    def createShield(self):
        pass
class HumanFactory(ArmyFactory):
    def createSword(self):
        return Sword('человек')
    def createShield(self):
        return Shield('человек')
class OrcFactory(ArmyFactory):
    def createSword(self):
        return Sword('орк')
    def createShield(self):
        return Shield('орк')

class House:
    def __init__(self):
        self.walls = ''
        self.roof = ''

class HouseBld:
    def __init__(self):
        self.house = House()
    def buildWalls(self):
        self.house.walls = 'каменные стены'
    def buildRoof(self):
        self.house.roof = 'деревянная крыша'
    def getResult(self):
        return self.house

class Director:
    def __init__(self, builder):
        self.builder = builder
    def build(self):
        self.builder.buildWalls()
        self.builder.buildRoof()


game1 = Game()
game2 = Game()
print(game1 is game2)
ArcherFactory().attack()
WarriorFactory().attack()
human = HumanFactory()
orc = OrcFactory()
print(human.createSword().race, human.createShield().race)
print(orc.createSword().race, orc.createShield().race)
builder = HouseBld()
director = Director(builder)
director.build()
house = builder.getResult()
print(house.walls, house.roof)
