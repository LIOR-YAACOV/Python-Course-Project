from Person import Person
from input_validation import mustBeNumberCheck
from project_exceptions import InvalidInput

# Inheritance Syntax
class Student(Person):
    def __init__(self, id):
        super().__init__(id)
        self._field_of_study = input("Field of study: ")
        self._year_of_study = input("Year of study: ")
        self._year_of_study = mustBeNumberCheck("Year of study", self._year_of_study)
        self._score_avg = input("Score average: ")
        self._score_avg = mustBeNumberCheck("Score average", self._score_avg)

    def getFieldOfStudy(self):
        return self._field_of_study

    def getYearOfStudy(self):
        return self._year_of_study    

    def getScoreAvg(self):
        return self._score_avg

    def printPerson(self, index = None):
        super().printPerson(index)
        print("\tField of Study: " + self.getFieldOfStudy())
        print("\tYear of Study: " + str(self.getYearOfStudy()))
        print("\tScore average: " + str(self.getScoreAvg()))
        

if __name__ == "__main__":
    # student1 = Student(1, "Charlie", 22, "Computer Science", 3, 88.5)
    # student1.printPerson()
    
    try:
        student2 = Student()
        student2.printPerson()
        student3 = Student()
        student3.printPerson()
    except InvalidInput as e:
        print(e)