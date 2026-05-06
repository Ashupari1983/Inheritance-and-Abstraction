from abc import ABC, abstractmethod

class parent(ABC):

    @abstractmethod
    def walk(self):
        pass

class snake(parent):
    
    def walk(self):
        print("I can slither.")

class spider(parent):
    
    def walk(self):
        print("I can crawl.")

class dog(parent):

    def walk(self):
        print("I can walk.")

a = snake()
b = spider()
c = dog()

a.walk()
b.walk()
c.walk()
