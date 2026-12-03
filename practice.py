class Pokemon:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    def heal(self, amount):
        self.hp += amount
        
pikachu = Pokemon("Pikachu", 50)

pikachu.heal(20)

print(pikachu.hp)  