from abc import ABC, abstractmethod

class Animal(ABC):


    def move(self):
        pass

class Human(Animal):

    def move(self):
        print("i can walk and run")


class Bird(Animal):

    def move(self):
        print("i can fly!!")

class Dog(Animal):
    def move(self):
        print("i can bite ")

class Cat(Animal):

    def move(self):
        print("i can jump from building")

r = Human()
r.move()

q = Bird()
q.move()

r = Dog()
r.move()

q = Cat()
q.move()

