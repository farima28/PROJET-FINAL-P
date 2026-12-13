depenses=[]

def ajouter_depense(montant,categorie,date,description):
    numero =len(depenses)+1
    depenses={
        "numero":numero,
        "montant":montant,
        "categorie":categorie,
        "date":date,
        "description":description
    }
    depenses.append(depenses)
    
def rechercher_depense(numero):
    for indice, depense in enumerate(depenses):
        if depense["numero"]==numero:
            return indice
        return -1
def modifier_depenses(numero,montant,categorie,date,description):
    indice = rechercher_depense(numero)
    if indice !=-1:
        depenses[indice]["montant"]=montant
        depenses[indice]["categorie"]=categorie
        depenses[indice]["date"]=date
        depenses[indice]["description"]=description
        return True
    return False

def afficher_depenses():
    for depense in depenses:
        print(depense)
    
        
    