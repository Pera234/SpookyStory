import states
def begin() :

    welkom()
    spook()
    print("Je staat in een grote TUIN, volgegroeid met planten.")
    print("In de TUIN is een spook verstopt achter een boom.")
    print("roep je een SPREUK uit of vlucht je het HUIS in?")
    antwoord = input(">")
    if antwoord == "HUIS" :
        states.locatie = "GANG"
    elif antwoord == "SPREUK" :
        states.locatie = "ZWEMBAD"
