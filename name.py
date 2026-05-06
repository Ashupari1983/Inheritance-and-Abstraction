class person():

    def __init__(self, lname, fname):
        self.fname = fname
        self.lname = lname

    def printname(self):
        print(self.fname, self.lname)

class child(person):

    def __init__(self, lname, fname, year):
        super().__init__(lname, fname)
        self.gradyear = year

ob = child("Mandal", "Navika", 2029)

ob.printname()
print(ob.gradyear)