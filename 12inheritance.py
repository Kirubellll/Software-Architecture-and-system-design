class animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        return f"{self.name} ({self.age} yrs)"


class dog(animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)  # Reuses animal.__init__ to set name and age
        self.breed = breed            # Extra attribute specific to dog

    def speak(self):
        return f"{self.name} says: Woof!"


d1 = dog("Rex", 3, "German Shepherd")
print(d1.info())   # Rex (3 yrs) — inherited from animal
print(d1.breed)    # German Shepherd — added on dog
print(d1.speak())  # Rex says: Woof! — method on dog
