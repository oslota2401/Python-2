#Owen Slota
#Numerology Classes
#This assignment was tricky in a good way, I enjoyed most of the struggle
#This assignment was kind of overwhelming, I think numbers just throw my brain off lol
#It would have been interesting to use classes on the planetary weights asignment
#it could help with holding data for each planet and the calculations
#I learned about numerology as i had no clue what it was beforehand 
#also learned about how public and private methods can be utilized 


#create the class and constructor 
class Numerology:

    def __init__(self, sNameOS, sDobOS):
        self.__sNameOS = sNameOS.upper()
        self.__sDobOS = sDobOS   

#returns the saved name and birthdate
    def getName(self):
        return self.__sNameOS
    def getBirthdate(self):
        return self.__sDobOS
    
#function to add numbers until one digit remains
    def __reduceNumber(self, iNumOS):
        while iNumOS > 9:
            iSumOS = 0
            for sDigitOS in str(iNumOS):
                iSumOS += int(sDigitOS)
            iNumOS = iSumOS
        return iNumOS
    
#give each letter a value based on the conversion thingy
    def __letterValue(self, sCharOS):
        if sCharOS in "AJS":
            return 1
        elif sCharOS in "BKT":
            return 2
        elif sCharOS in "CLU":
            return 3
        elif sCharOS in "DMV":
            return 4
        elif sCharOS in "ENW":
            return 5
        elif sCharOS in "FOX":
            return 6
        elif sCharOS in "GPY":
            return 7
        elif sCharOS in "HQZ":
            return 8
        elif sCharOS in "IR":
            return 9
        else:
            return 0

#get the birth day number
    def getBirthDay(self):
        lsPartsOS = self.__sDobOS.split("/")
        iDaysOS = int(lsPartsOS[1])
        return self.__reduceNumber(iDaysOS)

#get life path number from full dob
    def getLifePath(self):
        iTotalOS = 0
        for sCharOS in self.__sDobOS:
            if sCharOS.isdigit():
                iTotalOS += int(sCharOS)
        return self.__reduceNumber(iTotalOS)

#get attitude number from month and day
    def getAttitude(self):
        lsPartsOS = self.__sDobOS.split("/")
        iMonthOS = int(lsPartsOS[0])
        iDayOS = int(lsPartsOS[1])
        return self.__reduceNumber(iMonthOS + iDayOS)
    
#get soul number from vowels in name
    def getSoul(self):
        iTotalOS = 0
        for sCharOS in self.__sNameOS:
            if sCharOS in "AEIOU":
                iTotalOS += self.__letterValue(sCharOS)
        return self.__reduceNumber(iTotalOS)
    
#get personality number from consonants
    def getPersonality(self):
        iTotalOS = 0
        for sCharOS in self.__sNameOS:
            if sCharOS.isalpha() and sCharOS not in "AEIOU":
                iTotalOS += self.__letterValue(sCharOS)
        return self.__reduceNumber(iTotalOS)
    
#get power name from soul and personality 
    def getPowerName(self):
        iSoulOS = self.getSoul()
        iPersonalityOS = self.getPersonality()
        return self.__reduceNumber(iSoulOS + iPersonalityOS)
