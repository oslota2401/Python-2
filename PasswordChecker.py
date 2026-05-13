#Name: Owen Slota
#Assignment: Password Validator 
#Reflection: This assignment was interesting, I was a bit overwhelmed with this one and struggled in general but I enjoyed the process and im proud with my result.
#I tried to work in steps more than usual as there were so many criteria to meet, as for redundancy I stuck with the same structure for my loops and just reused the iLetterOS int 
#I think reusing the iLetterOS was great and taught me that I dont always need to create new variables I can reuse old ones if it makes sense (I hope)
#From now on i think ill take a more structured approach to my assignments. I think this code look better than my previous submissions 

def main():
#get name input 
    sNameOS = input("Enter full name such as John Smith: ")
    
    #split the first name and last name 
    sFirstOS = sNameOS.split()[0]
    sLastOS = sNameOS.split()[1]
   
    #get initials from the name
    sInitialsOS = sFirstOS[0] + sLastOS[0]

    #loop for valid password
    bDoneOS = False
    while bDoneOS == False:
        sPasswordOS = input("Enter new password: ")
        bValidOS = True

        #check password lenght 
        if len(sPasswordOS) < 8 or len(sPasswordOS) > 12:
            print("Password must be between 8 and 12 characters")
            bValidOS = False

        #check if it starts with pass
        if sPasswordOS.startswith("Pass") or sPasswordOS.startswith("pass"):
            print("Password can't start with Pass.")
            bValidOS = False
        
        #checks for at least 1 uppercase letter
        bUpperOS = False
        iLetterOS = 0
        while iLetterOS < len(sPasswordOS):
            if sPasswordOS[iLetterOS].isupper():
                bUpperOS = True
            iLetterOS += 1
        if bUpperOS == False:
            print("Password must contain at least 1 uppercase letter")
            bValidOS = False

        #checks for at least 1 lowercase letter
        bLowerOS = False
        iLetterOS = 0
        while iLetterOS < len(sPasswordOS):
            if sPasswordOS[iLetterOS].islower():
                bLowerOS = True
            iLetterOS += 1
        if bLowerOS == False:
            print("Password must contain at least 1 lowercase letter")
            bValidOS = False
        
        #checks for at least 1 digit 
        bDigitOS = False
        iLetterOS = 0
        while iLetterOS < len(sPasswordOS):
            if sPasswordOS[iLetterOS].isdigit():
                bDigitOS = True
            iLetterOS += 1
        if bDigitOS == False:
            print("Password must contain at least 1 number")
            bValidOS = False

        #checks for at least 1 special character
        sSpecialOS = "!@#$%^"
        bSpecialOS = False
        iLetterOS = 0
        while iLetterOS < len(sPasswordOS):
            if sPasswordOS[iLetterOS] in sSpecialOS:
                bSpecialOS = True
            iLetterOS += 1
        if bSpecialOS == False:
            print("Password must contain at least 1 of these special characters: ! @ # $ % ^")
            bValidOS = False
        
        #makes sure initials arent in the password
        if sInitialsOS.lower() in sPasswordOS.lower():
            print("Password must not contain user initials.")
            bValidOS = False
        
        #check for repeated characters & print results
        sLowerOS = sPasswordOS.lower()
        iLetterOS = 0
        bPrintedHeaderOS = False
        sCheckedOS = ""
        while iLetterOS < len(sLowerOS):
            if sLowerOS[iLetterOS] not in sCheckedOS:
                iCountOS = sLowerOS.count(sLowerOS[iLetterOS])
                if iCountOS > 1:
                    if bPrintedHeaderOS == False:
                        print("These characters appear more than once:")
                        bPrintedHeaderOS = True
                    print(sLowerOS[iLetterOS] + ":", iCountOS, "times")
                    bValidOS = False
                sCheckedOS = sCheckedOS + sLowerOS[iLetterOS]
            iLetterOS += 1

        #if password valid exit loop 
        if bValidOS == True:
            print("Password is valid and OK to use.")
            bDoneOS = True
        
main()