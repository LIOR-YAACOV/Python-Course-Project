from enum import Enum, auto

class Option(Enum):
    SAVE_NEW_ENTRY = auto() # or use integer value
    SEARCH_BY_ID = auto()
    PRINT_AGE_AVERAGE = auto()
    PRINT_ALL_NAMES = auto()
    PRINT_ALL_IDS = auto()
    PRINT_ALL_ENTRIES = auto()
    PRINT_ENTRY_BY_INDEX = auto()
    SAVE_ALL_DATA = auto()
    TRY_EXIT = auto()
    INVALID_OPTION = auto()

def printError(option):
    print("Error: Option [" + option + "] does not exist. Please try again")
