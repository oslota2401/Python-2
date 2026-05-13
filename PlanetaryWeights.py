#Name: Owen Slota
#Assignment: Planetary Weights Dictionaries 
#Reflection: I liked coming back to this assignment. Its nice to see how much Ive learned and how my code has changed since the first time doing this.
#Again, struggling with indentation. I kept getting errrors but eventually figured it out.
#It was nice working with dictionaries, makes things easier than the alternative. Pickling is cool I can only imagine its usefulness in the field 
#First thing I learned was pickle seems to be a very versatile tool, its also sick to be importing tools into my code finally
#I also learned how to debug a little better, I kept getting syntax and nameerrors because id forget the OS suffix in some places and indentation in others.

import pickle 

def main():
    #Dictionary with the surface gravity of planets 
    dictPlanetGravity = {
        "Mercury": 0.38,
        "Venus": 0.91,
        "Moon": 0.165,
        "Mars": 0.38,
        "Jupiter": 2.34,
        "Saturn": 0.93,
        "Uranus": 0.92,
        "Neptune": 1.12,
        "Pluto": 0.066 }
   
    #File that stores history 
    sFileName = "osPlanetaryWeights.db"
   
    #Open and load history; create empty if none
    try:
        fileInOS = open(sFileName, "rb")
        dictPlanetHistoryOS = pickle.load(fileInOS)
        fileInOS.close()
    except:
        dictPlanetHistoryOS = {}
    
    #Ask if user wants the history
    sChoiceOS = input("Would you like to see the history y/n: ")
    if sChoiceOS.lower() == "y":
        #Loop for saved users
        for sPersonOS in dictPlanetHistoryOS:
            dictPersonWeightsOS = dictPlanetHistoryOS[sPersonOS]
            print(f"\n{sPersonOS}, here are your weights on our Solar System's planets.")
            
            #Display stored weights
            for sPlanetOS in dictPersonWeightsOS:
                fWeightOS = dictPersonWeightsOS[sPlanetOS]
                print(f"Weight on {sPlanetOS:<8}: {fWeightOS:10.2f}")

    #Loop for checking users
    while True:
        sNameOS = input("\nWhat is your name (enter key to quit): ")
        if sNameOS == "":
            break

        #Check if name already exists regardless of case
        if sNameOS.lower() in (nameOS.lower() for nameOS in dictPlanetHistoryOS):
            print(f"{sNameOS} is already in the history file. Enter a unique name.")
            continue

        #Ask for users weight with check
        while True:
            try:
                fWeightEnteredOS = float(input("What is your weight: "))
                break
            except:
                print("Invalid number. Try again.")

        #Dictionary to store users planet weights
        dictPersonWeightsOS = {}
        print(f"\n{sNameOS}, here are your weights on our Solar System's planets.")

        #Calculate users weight for each planet
        for sPlanetOS in dictPlanetGravity:
            fGravityOS = dictPlanetGravity[sPlanetOS]
            fPlanetWeightOS = fWeightEnteredOS * fGravityOS
            dictPersonWeightsOS[sPlanetOS] = fPlanetWeightOS
            print(f"Weight on {sPlanetOS:<8}: {fPlanetWeightOS:10.2f}")

        #Store results in the history dictionary
        dictPlanetHistoryOS[sNameOS] = dictPersonWeightsOS
       
        #Save history to the file
        fileOutOS = open(sFileName, "wb")
        pickle.dump(dictPlanetHistoryOS, fileOutOS)
        fileOutOS.close()

main()