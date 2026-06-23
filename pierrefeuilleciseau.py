import random

def jouer():
    while True:
        position = input("youpi choisis ta main : | P - Pierre | F - Feuille | C - Ciseaux |: ")

        #position2 = position
        position = position.upper()
        lettres = ["P", "F", "C"]
        lettresentier = ["Pierre", "Feuille", "Ciseaux"]

        isvalid : bool = False
        # Boucle foreach basique
        resultatindex = random.randint(0, len(lettres) - 1)
        for lettre in lettres:
            #print(lettre)
            if lettre== position:
                isvalid=True
        
        if isvalid:
            victory = 0
            victory = checkvictory(lettres,resultatindex,"P","C",victory,position)
            victory = checkvictory(lettres,resultatindex,"C","F",victory,position)
            victory = checkvictory(lettres,resultatindex,"F","P",victory,position)
            
            printresult(victory,lettresentier,resultatindex,0)
            printresult(victory,lettresentier,resultatindex,1)
            printresult(victory,lettresentier,resultatindex,2)
        else : 
            print("Entrez une lettre valide. Youpi")
        
    
    #for i in range(13):
    #    print("non")
    #pass


def printresult(victory,lettresentier,resultatindex,victoryindex) :
     resultat = ["c'est perdu", "match nul", "c'est gagné"]
     if victory == victoryindex:
        print(f"L'autre joueur à fait {lettresentier[resultatindex]}, {resultat[victory]}, youpi")

def checkvictory(lettres,resultatindex,lettre1,lettre2,basevictory,position) -> int:
    victory = basevictory
    if position == lettre1:
        if lettres[resultatindex] == lettre1:
                victory=1
        if lettres[resultatindex] == lettre2:
                victory=2
    return victory


jouer()