import states

def begin() :
    print("Je staat voor het zwembad. Aan de rand liggen veel discolampen.")
    print("Er zit een KNOP in het zwmembad die de discolampen uit zet")
    antwoord = input(" >")
    if antwoord == "KNOP" :
        states.KNOP = True 
    print("Als de lichten uit gaat opent een portaal SPRING je erin of niet?")
    antwoord = input(">")
    if antwoord == "SPRING" :
        states.locatie == "HUIS"
        
        