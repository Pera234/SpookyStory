import states

def begin() :
    welkom()
    spook() 
    print("Je staat voor een verlaten huis")
    print("GA je de DEUR binnen of ga je de TUIN in?")
    antwoord = input(">")
    if antwoord == "DEUR" :
        states.locatie = "GANG"
        
def welkom() :
    print("Je staat in een TUIN voor een HUIS")
    
def spook() :
    print("Voor je staat een geest")
    print("Je kunt hem wegjagen door een toverspreuk uit te spreken")
    spreuk = input(">")
    print("Je roept", spreuk)
    print("Het spook is geschrokken en vlugt het huis in")
    states.spookWegGejaagd = True

    
    
          