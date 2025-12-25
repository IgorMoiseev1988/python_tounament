import random
import time

class Unit:

    def __init__(self, name: str, str: int = None, vit: int = None):
        self.name = name
        self.str = str if str is not None else random.randint(1, 10)
        self.vit = vit if vit is not None else random.randint(1, 10)
        self.health = self.vit * 10
        self.exp = 0
        self.lvl = 1
        

    def Introduce(self) -> str:
        return f"{self.name} [Str: {self.str}, Vit: {self.vit}, LVL: {self.lvl}, Exp: ({self.exp}/{self.lvl * 10}), Health: {self.health}]"

    def Atack(self) -> float:
        return self.str * ((self.lvl * 0.1 - 0.1) + 1) * random.uniform(0.75, 1.25)
    
    def IsAlive(self) -> bool:
        return self.health > 0
    def FullHeal(self) -> None:
        self.health = self.vit * 10
        
    def AddExp(self, exp: int) -> None:
        Out(f"{self.name} get {exp} exp")
        self.exp += exp
        if (self.exp >= self.lvl * 5):
            Out(f"{self.name} LVLUP!")
            self.exp -= self.lvl * 5
            self.lvl += 1
        

def FilterAliveUnits(unit: Unit) -> bool:
    return unit.IsAlive()

def Out(msg: str, new_line: bool = True) -> None:
    if new_line:
        print(msg)
        time.sleep(0.5)
    else:
        print(msg, end=' | ')

def IntInput(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ты уверен что означает 'Количество'? Попробуй еще раз")

def CreateUnits(userName: str, botCount: int) -> list[Unit]:
    units = list()
    units.append(Unit(userName, 2, 2))
    for i in range(botCount):
        units.append(Unit(f"Bot_{i + 1:0>2}"))
    return units

def SplitUnitsToAlivePairs(units: list[Unit]) -> list[tuple[Unit, Unit]]:
    res = list()
    u1 = None
    for u in units:
        if u.IsAlive():
            if u1 is None:
                u1 = u
            else:
                res.append((u1, u))
                u1 = None
    if u1 is not None:
        res.append((u1, None))
    return res

def Fight(unit1: Unit, unit2: Unit) -> tuple[Unit, Unit]:
    print(f"Fight {unit1.name} vs {unit2.name}")
    i = 0
    while unit1.health > 0 and unit2.health > 0:
        dmg = unit1.Atack()
        unit2.health -= dmg
        Out(f"{unit2.name:8s} {unit2.health:.2f}HP (-{dmg:.2f})", (False if i % 2 == 0 else True))
        unit1, unit2 = unit2, unit1
        i += 1
    if unit1.health < unit2.health:
        unit1, unit2 = unit2, unit1
    if i % 2 != 0:
        Out("")
    Out(f"{unit1.name} WIN")
    return unit1, unit2

def Tournament(units: list[Unit]) -> Unit:
    while True:
        units_pairs = SplitUnitsToAlivePairs(units)
        if len(units_pairs) < 2:
            u1, u2 = units_pairs[0]
            if u2 is None:
                return u1
        for pair in units_pairs:
            u1, u2 = pair
            if u1 is not None and u2 is not None:
                win, lose = Fight(u1, u2)
                win.FullHeal()
                win.AddExp(lose.lvl)
            


userName = input("Введи свое имя, смертный!: ")
botCount = IntInput("Какое количество противников ты готов победить?: ")

units = CreateUnits(userName, botCount)

Out(f"Всего: {len(units)}")
Out("Список участников")
for u in units:
    Out(u.Introduce())

twinner = Tournament(units)
Out(f"Победитель турнира: {twinner.name}")



