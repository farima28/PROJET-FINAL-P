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
        
def filtrer_par_periode(date_debut, date_fin):

    return [

        d for d in depenses

        if date_debut <= d["date"] <= date_fin

    ]

def filtrer_par_categorie(categorie):

    return [

        d for d in depenses

        if d["categorie"].lower() == categorie.lower()

    ]

def filtrer_par_montant(minimum, maximum):

    return [

        d for d in depenses

        if minimum <= d["montant"] <= maximum
    ]
    
def montant_total():

    return sum(d["montant"] for d in depenses)

def depense_moyenne():

    if len(depenses) == 0:

        return 0

    return montant_total() / len(depenses)

def depense_plus_elevee():

    if len(depenses) == 0:

        return None

    return max(depenses, key=lambda d: d["montant"])

def total_par_categorie():

    totaux = {}

    for d in depenses:

        categorie = d["categorie"]

        totaux[categorie] = totaux.get(categorie, 0) + d["montant"]
    
        
    