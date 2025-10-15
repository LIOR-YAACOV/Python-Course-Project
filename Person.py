from project_exceptions import InvalidInput, IdAlreadyExists
from input_validation import mustBeNumberCheck

class Person():
    def __init__(self, id):
        self._id = id
        self._name = input("Name: ")
        self._age = input("Age: ")
        self._age = mustBeNumberCheck("Age", self._age)

    def getID(self):
        return self._id
    
    def getName(self):
        return self._name
    
    def getAge(self):
        return self._age
    
    def getPersonString(self):
        #better to use getter even inside class
        return f"The person {self.getName()} is {self.getAge()} years old and he has ID {self.getID()},"
    
    def printPerson(self, index = None):
        if index != None:
            print(str(index) + ". " + str(self.getID()))
        else:
            print("ID: " + str(self.getID()))
        print("\tName: " + self.getName())
        print("\tAge: " + str(self.getAge()))
                 
if __name__ == "__main__":
    person1 = Person()
    person1.printPerson()
    person2 = Person()
    person2.printPerson(2)
    
    if person1.getName() != "Alice":
        print(f"Error name should be Alice not {person1.getName()}")
    if person1.getAge() != 30:
        print(f"Error age should be 30 not {person1.getAge()}")

    try:    
        p3 = Person()
        p3.printPerson()
        p4 = Person()
    except (InvalidInput, IdAlreadyExists) as e:
        print(e)
    