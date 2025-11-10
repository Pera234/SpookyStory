import states

def begin() :
    print("Je staat in een gang met een TRAP")
    if states.mesGepakt == False :
        print("Voor je is een DEUR")
    antwoord = input(">")
    if antwoord == "DEUR" :
        states.mesGepakt = True
        states.locatie = "GANG"
    elif antwoord == "TRAP" :
        states.locatie = "ZOLDER"
    else :
        states.locatie = "GANG"
        
    
    