class Student:
    def init(self, name, age, klass):
        self.name = name
        self.age = age
        self.klass = klass

    def str(self):
        return f"Имя: {self.name} \nВозраст: {self.age} \nКласс: {self.klass}"






a = Student('Ivan', 15, 9)
b = Student('Vsevolod', 18, 11)

print(b)