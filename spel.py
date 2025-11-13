import states
import huis
import gang
import tuin
import zolder
import zwembad

while True :
    if states.locatie == "HUIS" :
        huis.begin()
    elif states.locatie == "GANG" :
        gang.begin()
    elif states.locatie == "TUIN" :
        tuin.begin()
    elif states.locatie == "ZOLDER" :
        zolder.begin ()
    elif states.locatue == "ZWEMBAD" :
        zwembad.begin () 
   