import json

def sauvegarder_utilisateur(utilisateur):
    with open("utilisateur.json", "w",encoding="utf-8") as fichier:
        json.dump(utilisateur, fichier, indent=4, ensure_ascii=False)
        
def charger_utilisateur():

    try:

        with open("utilisateur.json", "r", encoding="utf-8") as fichier:

            return json.load(fichier)

    except FileNotFoundError:

        return {

            "prenom": "",

            "nom": "",

            "age": 0,

            "courriel": ""

        }
        
def sauvegarder_depenses(depenses):

    with open("depenses.json", "w", encoding="utf-8") as fichier:

        json.dump(depenses, fichier, indent=4, ensure_ascii=False)
        
def charger_depenses():

    try:

        with open("depenses.json", "r", encoding="utf-8") as fichier:

            return json.load(fichier)

    except FileNotFoundError:
        return[]