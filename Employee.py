from Person import Person
from input_validation import mustBeNumberCheck
from project_exceptions import InvalidInput

# Inheritance Syntax
class Employee(Person):
    def __init__(self, id):
        super().__init__(id)
        self._field_of_work = input("Field of work: ")
        self._salary = input("Salary: ")
        self._salary = mustBeNumberCheck("Salary", self._salary)

    def getFieldOfWork(self):
        return self._field_of_work    

    def getSalary(self):
        return self._salary
    
    def printPerson(self, index = None):
        super().printPerson(index)
        print("\tField of Work: " + self.getFieldOfWork())
        print("\tSalary: " + str(self.getSalary()))


if __name__ == "__main__":
    try:
        emp2 = Employee()
        emp2.printPerson()
        emp3 = Employee()
        emp3.printPerson()
    except InvalidInput as e:
        print(e)