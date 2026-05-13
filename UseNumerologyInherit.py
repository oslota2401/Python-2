#Owen Slota
#Numerology Inheritance 
#This part of the assignment was pretty straightforward, made sure to check for a name, also to make sure it runs(whoops)
#Decoration changes the way a function or class is able to be used by the program without changing the function or class in itself
#I learned that my lifepath description is The Humanitarian
#i also learned more about inheritence and how it works with child and parent classes
from NumerologyLifePathDetails import Numerology

class NumerologyLifePathDetails(Numerology):
    def __init__(self, sNameOS, sBirthdateOS):
        super().__init__(sNameOS, sBirthdateOS)

    #Lifepath Description Property
    @property
    def LifePathDescription(self):
        dDescriptionsOS = {
            1: "The Independent: Wants to work think for themselves",
            2: "The Mediator: Avoids conflict and wants love and harmony",
            3: "The Performer: Likes music, art and to perform or get attention",
            4: "The Teacher: Truth Seeker is meant to be a teacher or mentor and is truthful",
            5: "The Adventurer: Likes to travel and meet others, often a extrovert",
            6: "The Inner Child: Is meant to be a parent and/or one that is young at heart",
            7: "The Naturalist: Enjoy nature and water and alternative life paths, open to spirituality",
            8: "The Executive: Gravitate to money and power",
            9: "The Humanitarian: Helps others and/or experiences pain and learns the hard way"
        }
        return dDescriptionsOS.get(self.LifePath, "No description available")

#main asking for input and giving output
def main():
    sNameOS = input("Enter your full name: ")
    while not sNameOS.strip():
        print("Name cannot be empty. Please enter your full name.")
        sNameOS = input("Enter your full name: ")
    sBirthdateOS = input("Enter your birthday (mm-dd-yyyy): ")
    while len(sBirthdateOS) != 10 or sBirthdateOS[2] != "-" or sBirthdateOS[5] != "-" or not sBirthdateOS.replace("-", "").isdigit():
        print("Invalid date format. Please use mm-dd-yyyy.")
        sBirthdateOS = input("Enter your birthday (mm-dd-yyyy): ")
    cNumerologyOS = NumerologyLifePathDetails(sNameOS, sBirthdateOS)
    print()
    print("Name:", cNumerologyOS.Name)
    print("Birthdate:", cNumerologyOS.Birthdate)
    print("Attitude Number:", cNumerologyOS.Attitude)
    print("Birth Day Number:", cNumerologyOS.BirthDay)
    print("Life Path Number:", cNumerologyOS.LifePath)
    print("Personality Number:", cNumerologyOS.Personality)
    print("Power Name Number:", cNumerologyOS.PowerName)
    print("Soul Number:", cNumerologyOS.Soul)
    print("Life Path Description:", cNumerologyOS.LifePathDescription)

if __name__ == "__main__":
    main()