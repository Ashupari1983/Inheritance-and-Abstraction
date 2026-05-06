class person(object):

    def __init__(self, name, idnumber):
        self.name = name
        self.idnumber = idnumber

    def display(self):
        print(self.name)
        print(self.idnumber)

class employee(person):

    def __init__(self, name, idnumber, salary, position):
        self.salary = salary
        self.position = position

        super().__init__(name, idnumber)

a = employee("xyz", 12345, 20000, "Intern")

a.display()