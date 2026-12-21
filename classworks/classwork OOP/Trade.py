class Potion:
    def __init__(self, name, weight, price):
        self.name = name
        self.weight = weight
        self.price = price

    def __str__(self):
        return f"Зелье {self.name} ({self.weight} кг, {self.price} монет)"
    __repr__ = __str__


class Satchel:
    def __init__(self, max_weight, max_items):
        self.potions = []
        self.max_weight = max_weight
        self.max_items = max_items

    def put(self, potion):
        if self.can_store(potion):
            self.potions.append(potion)
            return True
        else:
            return False

    def total_weight(self):
        sum = 0
        for p in self.potions:
            sum += p.weight
        return sum

    def number_of_items(self):
        return len(self.potions)

    def can_store(self, potion):
       return ((self.total_weight() + potion.weight < self.max_weight)
               and (self.max_items > self.number_of_items()))
    def take_out(self,target_name):
        for i,potion in enumerate(self.potions):
            if potion.name.lower()==target_name.lower():
                return self.potions.pop(i)
        return None
    def show_satchel(self):
        for p in self.potions:
            print(p)

    def __len__(self):
        return len(self.potions)







class Alchemist:
    def __init__(self, name,satchel=None):
        self.name = name
        self.satchel=satchel
        if satchel == None:
            self.satchel = Satchel(10, 5)

    def collect_potion(self,potion):
        if self.satchel.can_store(potion):
            self.satchel.potions.append(potion)
            print("Успешно получено")
        else:
            print("Нельзя положить в сумку")

    def show_inventory(self):
        print(self.name)
        print(self.satchel.potions)
    def gift_potion(self,other_alchemist,potion_name):
        potion=self.satchel.take_out(potion_name)
        if potion is not None:
            other_alchemist.collect_potion(potion)
        else:
            print("Не найдено")
    def use_potion(self,potion_name):
        if self.satchel.take_out(potion_name) == None:
            return "Не найдено"
        else:
            return f"Использовано зелье {potion_name}. "

    def find_best_potion(self):
        l=[]
        for p in self.satchel.potions:
            l.append(p.price)
        i=l.index(max(l))
        return self.satchel.potions[i]






    def __str__(self):
        return f"Name: {self.name}. Satchel size = {len(self.satchel)}."

if __name__ == "__main__":
    z1 = Potion('ловкость', 1, 100)
    z2 = Potion('сила', 0.5, 75)
    z3 = Potion('интеллект', 0.5, 75)
    z4 = Potion('магия', 0.5, 75)

    smk = Satchel(4, 3)



    warrior=Alchemist("Воин")
    mag=Alchemist("Маг", smk)

    mag.collect_potion(z1)
    mag.collect_potion(z2)
    mag.show_inventory()
    mag.show_inventory()
    print(mag.find_best_potion())
    mag.gift_potion(warrior,'ловкость')
    warrior.show_inventory()


