from Person import Person
from Student import Student
from Employee import Employee
from input_validation import mustBeNumberCheck
from menu_option import Option
from project_exceptions import IdAlreadyExists, InvalidInput

def printMenu():
    for i in range(1, len(Option)):
        print(f"{i}. {Option(i).name.replace("_"," ")}")
        
def getNewID(data_dict):
    new_id = input("ID: ")
    new_id = mustBeNumberCheck("ID", new_id)

    if new_id in data_dict:
        person = data_dict[new_id]
        name, age = person.getName(), person.getAge()
        raise IdAlreadyExists(name, age)
    
    return new_id
    
def getProfile(data_dict: dict):
    profile = input("Please enter the profile you want to create (0 - Person, 1 - Student, 2 - Employee): ")
    profile = mustBeNumberCheck("Profile", profile)
    person_types = [Person, Student, Employee]
    
    if profile >= len(person_types):
        print(f"Error: {profile} is illegal profile.")
        return None
    
    new_id = getNewID(data_dict)
    
    try:
        new_person = person_types[profile](new_id)
        return new_person
    except InvalidInput as e: 
        data_dict.pop(new_id, None)
        raise e

def printEntry(person, index:int = None):
    person.printPerson(index)
        
def endIterationMessage():
    input("Press Enter to continue ")