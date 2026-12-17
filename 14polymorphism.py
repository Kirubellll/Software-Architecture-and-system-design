class Dog:
    def speak(self) -> str:
        return "Woof!"


class Cat:
    def speak(self) -> str:
        return "Meow!"


class Duck:
    def speak(self) -> str:
        return "Quack!"


animals = [Dog(), Cat(), Duck()]

for animal in animals:
    print(animal.speak())
