import depenses as dp
import persisttence as ps


from utils import(
    saisir_utilisateur,
    afficher_utilisateur,
    modifier_utilisateur
)

utilisateur = ps.charger_utilisateur()
dp.depenses = ps.charger_depenses()



while True:

    print("\n===== GESTION DES DEPENSES PERSONNELLES =====")
    print("1. Gérer le profil utilisateur")
    print("2. Ajouter une dépense")
    print("3. Modifier une dépense")
    print("4. Supprimer une dépense")
    print("5. Afficher toutes les dépenses")
    print("6. Rechercher une dépense")
    print("7. Filtrer les dépenses")
    print("8. Afficher les statistiques")
    print("9. Sauvegarder les données")
    print("0. Quitter")

    choix = input("\nVotre choix : ")

    if choix == "1":

        if utilisateur["prenom"] == "":
            saisir_utilisateur(utilisateur)
        else:
            afficher_utilisateur(utilisateur)

            print("1. Modifier le profil")
            print("0. Retour")

            action = input("Votre choix : ")

            if action == "1":
                modifier_utilisateur(utilisateur)

    elif choix == "2":

        montant = float(input("Montant : "))
        categorie = input("Catégorie : ")
        date = input("Date : ")
        description = input("Description : ")

        dp.ajouter_depense(
            montant, categorie, date, description
        )

        print("Dépense ajoutée.")

    elif choix == "3":

        numero = int(input("Numéro de la dépense : "))
        montant = float(input("Nouveau montant : "))
        categorie = input("Nouvelle catégorie : ")
        date = input("Nouvelle date : ")
        description = input("Nouvelle description : ")

        if dp.modifier_depense(
            numero, montant, categorie, date, description
        ):
            print("Dépense modifiée.")
        else:
            print("Dépense introuvable.")

    elif choix == "4":

        numero = int(input("Numéro de la dépense : "))

        if dp.supprimer_depense(numero):
            print("Dépense supprimée.")
        else:
            print("Dépense introuvable.")

    elif choix == "5":

        dp.afficher_depenses()

    elif choix == "6":

        numero = int(input("Numéro de la dépense : "))
        indice = dp.rechercher_depense(numero)

        if indice != -1:
            print(dp.depenses[indice])
        else:
            print("Dépense introuvable.")

    elif choix == "7":

        print("1. Par période")
        print("2. Par catégorie")
        print("3. Par montant")

        filtre = input("Votre choix : ")

        if filtre == "1":
            debut = input("Date de début : ")
            fin = input("Date de fin : ")
            resultat = dp.filtrer_par_periode(debut, fin)

        elif filtre == "2":
            categorie = input("Catégorie : ")
            resultat = dp.filtrer_par_categorie(categorie)

        elif filtre == "3":
            minimum = float(input("Montant minimum : "))
            maximum = float(input("Montant maximum : "))
            resultat = dp.filtrer_par_montant(minimum, maximum)

        else:
            print("Choix invalide.")
            continue

        print(resultat)

    elif choix == "8":

        print("Montant total :", dp.montant_total())
        print("Dépense moyenne :", dp.depense_moyenne())
        print("Dépense la plus élevée :", dp.depense_plus_elevee())
        print("Total par catégorie :", dp.total_par_categorie())

    elif choix == "9":

        print("Fonctionnalité de sauvegarde à développer ultérieurement.")

    elif choix == "0":

        print("Merci d'avoir utilisé notre programme.")
        break

    else:

        print("Choix invalide. Veuillez réessayer.")