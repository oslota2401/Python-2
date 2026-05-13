#Owen Slota 
#Numerology Inheritance 
#This assignment along with the last few have been difficult for me, i tried to take into account some of the tips you gave on the last assignment along with the reduction method you included 
#Decoration as i understand it is a way to change how a function is used in code without changing what the function does, helping write cleaner, and more concise code 
#I learned how to properly implement @property
#This assignment also pushed me to use different skills we have learned, i kept using operators etc that i felt comfortable using (like the elif statements) opened my eyes to a broader horizon lol

class Numerology:
    def __init__(self, sNameOS, sBirthdateOS):
        self.__sNameOS = sNameOS.upper()
        self.__sBirthdateOS = sBirthdateOS

    #create the name property
    @property
    def Name(self):
        return self.__sNameOS
    @Name.setter
    def Name(self, sNameOS):
        self.__sNameOS = sNameOS.upper()

    #create birthdate property
    @property
    def Birthdate(self):
        return self.__sBirthdateOS
    @Birthdate.setter
    def Birthdate(self, sBirthdateOS):
        self.__sBirthdateOS = sBirthdateOS

    #attitude property
    @property
    def Attitude(self):
        lsDatePartsOS = self.__sBirthdateOS.split("-")
        iMonthOS = int(lsDatePartsOS[0])
        iDayOS = int(lsDatePartsOS[1])
        iTotalOS = iMonthOS + iDayOS
        while len(str(iTotalOS)) > 1:
            iTotalOS = (iTotalOS % 10) + (iTotalOS // 10)
        return iTotalOS

    #birthday property
    @property
    def BirthDay(self):
        lsDatePartsOS = self.__sBirthdateOS.split("-")
        iDayOS = int(lsDatePartsOS[1])
        while len(str(iDayOS)) > 1:
            iDayOS = (iDayOS % 10) + (iDayOS // 10)
        return iDayOS

    #lifepath property
    @property
    def LifePath(self):
        sBirthdateCleanOS = self.__sBirthdateOS.replace("-", "")
        iTotalOS = 0
        for sDigitOS in sBirthdateCleanOS:
            iTotalOS += int(sDigitOS)
        while len(str(iTotalOS)) > 1:
            iTotalOS = (iTotalOS % 10) + (iTotalOS // 10)
        return iTotalOS

    #personality property
    @property
    def Personality(self):
        sConsonantsOS = "BCDFGHJKLMNPQRSTVWXYZ"
        iTotalOS = 0
        for sLetterOS in self.__sNameOS:
            if sLetterOS in sConsonantsOS:
                iTotalOS += self.__getLetterValueOS(sLetterOS)
        while len(str(iTotalOS)) > 1:
            iTotalOS = (iTotalOS % 10) + (iTotalOS // 10)
        return iTotalOS

    #soul property
    @property
    def Soul(self):
        sVowelsOS = "AEIOU"
        iTotalOS = 0
        for sLetterOS in self.__sNameOS:
            if sLetterOS in sVowelsOS:
                iTotalOS += self.__getLetterValueOS(sLetterOS)
        while len(str(iTotalOS)) > 1:
            iTotalOS = (iTotalOS % 10) + (iTotalOS // 10)
        return iTotalOS

    #powername property
    @property
    def PowerName(self):
        iTotalOS = self.Soul + self.Personality
        while len(str(iTotalOS)) > 1:
            iTotalOS = (iTotalOS % 10) + (iTotalOS // 10)
        return iTotalOS

    #private helper function using dictionary
    def __getLetterValueOS(self, sLetterOS):
        dLetterValuesOS = {
            "A": 1, "J": 1, "S": 1,
            "B": 2, "K": 2, "T": 2,
            "C": 3, "L": 3, "U": 3,
            "D": 4, "M": 4, "V": 4,
            "E": 5, "N": 5, "W": 5,
            "F": 6, "O": 6, "X": 6,
            "G": 7, "P": 7, "Y": 7,
            "H": 8, "Q": 8, "Z": 8,
            "I": 9, "R": 9
        }

        return dLetterValuesOS.get(sLetterOS, 0)