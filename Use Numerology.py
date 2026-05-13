#Owen Slota
#Numerology Classes
#planning out everything was pretty rough but i liked how it was structured 
#i think my date validation is pretty good but struggled with calculations as a whole
#i learned it previously but i reassured myself that reusing logic helps a lot

#import numerology
from Numerology import Numerology

#main function for name and dob
def main():
    sNameOS = input("Enter client name: ").strip()
    while sNameOS == "":
        sNameOS = input("Enter client name: ").strip()
    sDobOS = input("Enter DOB (mm/dd/yyyy): ").strip()
    while not validDate(sDobOS):
        sDobOS = input("Enter DOB (mm/dd/yyyy): ").strip()
    cClientOS = Numerology(sNameOS, sDobOS)

#print name dob and calculated numbers 
    print()
    print("Client Name:", cClientOS.getName())
    print("Client DOB:", cClientOS.getBirthdate())
    print("Life Path:", cClientOS.getLifePath())
    print("Attitude:", cClientOS.getAttitude())
    print("Birth Day:", cClientOS.getBirthDay())
    print("Personality:", cClientOS.getPersonality())
    print("Power Name:", cClientOS.getPowerName())
    print("Soul:", cClientOS.getSoul())

#check for valid birthday
def validDate(sDobOS):
    sDobOS = sDobOS.replace("-", "/")
    if len(sDobOS) != 10:
        return False
    if sDobOS[2] != "/" or sDobOS[5] != "/":
        return False
    sMonthOS = sDobOS[0:2]
    sDayOS = sDobOS[3:5]
    sYearOS = sDobOS[6:10]
    if not (sMonthOS.isdigit() and sDayOS.isdigit() and sYearOS.isdigit()):
        return False
    return True


