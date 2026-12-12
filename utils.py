# Fonction pour la saisie et la verification du prénom et du nom
def saisir_nom(message):
    while True:
        nom = input(message).strip()

        if nom and all(
            caractere.isalpha() for caractere in nom
        ):
            return nom

        print("Erreur : veuillez entrer uniquement des lettres.")


# Fonction pour la saisie et la verification l'âge
def saisir_age():
    while True:
        try:
            age = int(input("Entrez votre âge : "))

            if age > 0:
                return age
            else:
                print("Erreur : l'âge doit être supérieur à 0.")

        except ValueError:
            print("Erreur : veuillez entrer un nombre entier.")


def saisir_utilisateur(utilisateur):
    print("\n--- Saisie des informations ---")

    utilisateur["prenom"] = saisir_nom("Entrez votre prénom : ")
    utilisateur["nom"] = saisir_nom("Entrez votre nom : ")
    utilisateur["age"] = saisir_age()
    utilisateur["courriel"] = input("Entrez votre courriel : ")

    return utilisateur


def afficher_utilisateur(utilisateur):
    print("\n--- Informations de l'utilisateur ---")

    print("Prénom :", utilisateur["prenom"])
    print("Nom :", utilisateur["nom"])
    print("Âge :", utilisateur["age"])
    print("Courriel :", utilisateur["courriel"])


def modifier_utilisateur(utilisateur):
    print("\n--- Modification des informations ---")

    print("1. Modifier le prénom")
    print("2. Modifier le nom")
    print("3. Modifier l'âge")
    print("4. Modifier le courriel")

    choix = input("Que souhaitez-vous modifier ? ")

    if choix == "1":
        utilisateur["prenom"] = saisir_nom("Nouveau prénom : ")

    elif choix == "2":
        utilisateur["nom"] = saisir_nom("Nouveau nom : ")

    elif choix == "3":
        utilisateur["age"] = saisir_age()

    elif choix == "4":
        utilisateur["courriel"] = input("Nouveau courriel : ")

    else:
        print("Choix invalide.")

    return utilisateur