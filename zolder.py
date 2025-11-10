import states

def begin() :
    print("Je staat op zolder.")
    print("Voor je staat een mysterieuze kist met een mes erin")
    if mesGepakt == False :
        print("Geen mes. Als je niet het mes pakt word je achterna gezeten door een moordenaar!")
    else :
        print("SPRING je uit het raam om te vluchten of ga je TERUG?")
        antwoord = input(">")
        if antwoord == "TERUG" :
            states.locatie = "GANG"
        elif antwoord == "SPRING" :
            states.locatie = "TUIN"
        