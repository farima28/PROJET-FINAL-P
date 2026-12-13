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
    