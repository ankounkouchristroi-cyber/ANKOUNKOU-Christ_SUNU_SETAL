from donnees import *
from fonction import *

choix = 0
while choix != 10:  
    affichage()
    try:
        choix = int(input("Entrez votre choix : "))
    except ValueError:
        print("Veuillez entrer un nombre valide.")
        input("Appuyez sur Entree pour continuer...")
        continue
    
    match choix:
        case 1:
            menage()
        case 2:
            ajouter_collecte()
        case 3:
            collecte_yes()
        case 4:
            zone()
        case 5:
            total = calcul()
            print(f" Total des abonnements : {total} FCFA")
        case 6:
            optimisation()
        case 7:
            taux_recyclage()
        case 8:
            menu_campagnes()
        case 9:
            menu_points()  
        case 10:               
            print("\n Merci d'avoir utilisé SUNU SETAL !")
            print("A bientôt!")
        case _:
            print("Choix invalide.")
    
    if choix != 10:  
        input("\nAppuyez sur Entree pour continuer...")