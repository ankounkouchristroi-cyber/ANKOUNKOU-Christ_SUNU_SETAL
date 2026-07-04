
from donnees import *
from datetime import datetime, timedelta
#affichage du menu
def affichage():
    print("******************BIENVENUE SUR SUNU SETAL******************")
    print("1. Ajouter un menage")
    print("2. Planifier une collecte")
    print("3. Marquer une collecte comme effectue")
    print("4. Afficher les zones non couvertes")
    print("5. Calculer le montant total des abonnements")
    print("6. Optimisation des tournees")     
    print("7. Taux de recyclage")             
    print("8. Compagne de sensibilisation")
    print("9. Points de collecte publics")    
    print("10. Quitter")                                              
#ajouter un menage
def menage():
    abonnements={
        "dechets menagers": 0,
        "Recyclables": 2000,
        "Electronique": 5000,
        "Dechets verts": 3000
    }
    global id_menage

    print("Ajouter un menage")
    adresse=input("entrez votre adresse : ")
    quartier=""
    while quartier not in quartierscouvert :
        quartier=input("entrez votre quartier : ")
        if quartier not in quartierscouvert :
            print("ce quartier ne fait pas parti des quartiers couvert par notre service. Veuillez saisir un quartier eligible(Mermoz,Fann,Ouakam,Yoff) : ")
    print("Quartier accepte")

    type_dechet=input("entrez votre type(dechets menagers,Recyclables,Electronique,Dechets verts) : ")
    if type_dechet not in abonnements :
        print("valeur invalide")
    else:
        tarif=abonnements.get(type_dechet)

    menage={
        "id_menage": id_menage,
        "Adresse":adresse,
        "quartier":quartier,
        "abonnement":tarif,
        "type_dechet": type_dechet
    }
    menages.append(menage)
    id_menage+=1
#ajouter une collecte
def ajouter_collecte():
    global id_collecte
    print("Planifier une collecte ")
    date=input("entrez la date(JJ/MM/YYYY) : ")
    Date=datetime.strptime(date, "%d/%m/%Y")
    #date_entier= int(datetime.strftime("%Y%m%Y"))
    date_entier= int(Date.timestamp())
    zone=""
    while zone not in quartierscouvert :
        zone=input("entrez votre quartier : ").capitalize()
        if zone not in quartierscouvert :
            print("ce zone ne fait pas parti des quartiers couvert par notre service. Veuillez saisir une zone eligible(Mermoz,Fann,Ouakam,Yoff) : ")
    print("Zone acceptee")
    Zone=quartierscouvert.get(zone)
    agent=input("entrez le nom de l'agent : ")
    collecte={
        "Id": id_collecte,
        "date_str": date,
        "date_entier": date_entier,
        "zone": zone,
        "infos": Zone,
        "agent":agent ,
        "effectuee": False
    }
    collectes.append(collecte)
    print("collecte ajoutee avec succes")
    id_collecte+=1
#afficher les collectes
def afficher_collecte():
    if not collectes:
        print("aucune collecte enregistree")
        return
    for collecte in collectes:
       abonne="Oui" if collecte["effectuee"] else "Non"
       print(f"{collecte['Id']}. collecte : ")
       print(collecte["date_str"]) 
       print(collecte["zone"])
       infos=collecte['infos']
       print(f"nombre de menage : {infos['nb_menage']}")
       print(f"frequence : {infos['frequence']}")
       print(collecte["agent"])
       print(abonne)
#marquer la collecte comme faite
def collecte_yes():
    print("marquer une collecte comme effectuee")
    choix=input("voudiez-vous changer marquer comme effectuer une collecte?(y/n) :").lower()
    if choix== 'y' :
        afficher_collecte()
        id=input("entrez l'id de la collecte a marquee")
        for collecte in collectes:
            if id== collecte["Id"]:
                collecte["effectuee"]= True
        print("marque avec succes")
        return
    if choix=='n':
        return  
#afficher les zones  
def zone():
    print("afficher les zones non couvertes ")
    for collecte in collectes:
        if collecte["zone"] not in quartierscouvert:
            print(collecte["zone"])

#calcul abonnement   
def calcul():
    prix=0
    for menage in menages:
        if menage["abonnement"]:
            prix+=menage.get("abonnement",0)
    return prix


#1er bonus optimisation
def optimisation():
    print("**********************Optimisation des collectes**********************")
    if not collectes:
        print("il y a aucune collecte")
        return
    list_zone={}
    for collecte in collectes:
        list_zone[collecte["zone"]]=0
    
    for collecte in collectes:
        zone=collecte["zone"]
        if zone in list_zone:
            list_zone[zone]+=1

    for zone, nombre in list_zone.items():
        infos=quartierscouvert[zone]
        print(f'{zone}: {nombre} collectes ({infos["frequence"]})')
    
    if collectes:
        zone_max=max(list_zone,key=list_zone.get)
        print(f'la zone qui a le plus de collecte est {zone_max} : {list_zone[zone_max]} collectes')
    
    for zone in quartierscouvert.keys():
        dates_list=[c["date_entier"] for c in collectes if c["zone"]==zone]
        if dates_list:
            derniere_date=max(dates_list)
            date=datetime.fromtimestamp(derniere_date)
            prochaine_date=date+timedelta(days=1)
            Date=prochaine_date.strftime('%d/%m/%Y')
            print(f'A {zone}, la collecte aura lieu {Date} ')
        else:
            print("aucune collecte planifiee")
     
#2eme bonus taux recyclage
def taux_recyclage():
    print("**********************Taux de recyclage**********************")
    if not menages:
        print("il y a aucun menage ")
        print("ajouter ")
        return
    
    zone_stats={}
    for z in quartierscouvert.keys():
        zone_stats[z]={
            "total": 0,
            "recyclable": 0,
            "non_recyclable": 0,
        }
    for m in menages:
        quartier=m.get("quartier")

        if quartier not in zone_stats:
            continue
        zone_stats[quartier]["total"]+=1
        type_dechet=str(m.get("type_dechet","")).lower()
        if type_dechet== "recyclables":
            zone_stats[quartier]["recyclable"]+=1
        else:
            zone_stats[quartier]["non_recyclable"]+=1
    recycle_global=0
    total_global=0
    for zone,nb in zone_stats.items():
        total=nb["total"]
        recyclable=nb["recyclable"]
        taux=(recyclable/total*100) if total> 0 else 0
        if taux >= 70:
            evaluation = "Excellent"
        elif taux >= 50:
            evaluation = " Bon"
        elif taux >= 30:
            evaluation = "Moyen"
        else:
            evaluation = "Faible"
        print(f"{zone:<15} {total:<8} {recyclable:<10} {taux:.1f}%     {evaluation}")
    
        total_global += total
        recycle_global += recyclable
        
    taux_global = (recycle_global / total_global * 100) if total_global > 0 else 0
    print(f" TAUX DE RECYCLAGE GLOBAL : {taux_global:.1f}%")

def ajouter_campagne():
    global id_campagne
    print("**********************Campagne de sensibilisation**********************")
    titre=input("entrez le titre")
    if not titre:
        print("titre obligatoire")
        return
    quartier=""
    while quartier not in quartierscouvert:
        quartier=input("entrez le quartier concerne (Mermoz/Fann/Ouakam/Yoff) : ").capitalize()
        if quartier not in quartierscouvert:
            print("entrez l'un de ses quatres quartiers disponibles")
            print("quartier disponible : Mermoz, Fann, Ouakam, Yoff ")
    print(f"quartier {quartier} accepte avec succes")
    Date=input("entrez la date (JJ/MM/YYYY) : ")
    Date_entier=datetime.strptime(Date, "%d/%m/%Y")
    date=int(Date_entier.timestamp())
    print("\n Theme a choisir par exemple : ")
    print("Tri des dechets")
    print("Reduction des dechets")
    print("propriete du quartier")
    print("les bienfaits d'un environnement propre")
    print("l'augmentation du taux de recyclage")
    theme=input("entrez le theme")
    if not theme:
        print("theme obligatoire")
        return
    try:
        participant=int(input("le nombre de participant : "))
    except ValueError:
        participant=0
    
    campagne={
        "id":id_campagne,
        "titre":titre,
        "quartier": quartier,
        "date_entier": date,
        "date_string":Date,
        "theme": theme,
        "participant": participant,
        "realisee": False

    }
    campagnes.append(campagne)
    id_campagne+=1
    print("\n Ajout avec succes")
    print(f"{id_campagne}")
    print(f"{titre}")
    print(f"{quartier}")
    print(f"{date}")
    print(f"{theme}")
    print(f"{participant}")

def afficher_campagne():
    print("Affichage des campagnes ")
    if not campagnes:
        print("aucune campagne enregistree")
        return
    for campagne in campagnes:
        print(f"{campagne['id']}")
        print(f"{campagne['titre']}")
        print(f"{campagne['quartier']}")
        print(f"{campagne['date_string']}")
        print(f"{campagne['theme']}")
        print(f"{campagne['participant']}")
        print(f"{campagne['realisee']}")

def marquer_campagne():
    print("marquer des campagnes comme realiser ")
    afficher_campagne()
    en_attente=[c for c in campagnes if c["realisee"]==False]
    if not en_attente:
        print("toutes les campagnes sont realisees")
        return
    print("les campagnes en attente : ")
    for e in en_attente:
        print(f"{e['id']}. {e['titre']} a {e['quartier']} sur le theme de {e['theme']} avec {e['participant']} participant, {e['date_string']}")
    idchoix=int(input("entrez l'id de la campagne a marquer"))
    for e in campagnes:
        if idchoix == e['id']:
            e['realisee']=True
            realise="realise" if e['realisee'] else "en attente"
            print(f"la campagne avec l'id {e['id']}")
            print(f"{e['id']}.{e['titre']}")
            print(f"{e['quartier']}")
            print(f"{e['date_string']}")
            print(f"{e['theme']}")
            print(f"{e['participant']}")
            print(f" a ete marque comme {realise} ")
            return
    print("aucun id ne correspond a celui-ci")

def menu_campagnes():
    choix=0
    while choix!=4:
        print("***************************BIENVENUE DANS LE MENU COMPAGNE***************************")
        print("1.  Creer une compagne")
        print("2.  Affichage des compagne existant")
        print("3.  marquer une compagne comme realisee")
        print("4.  Quitter")
        choix=int(input("entrez votre choix : "))
        match choix:
            case 1:
                ajouter_campagne()
            case 2:
                afficher_campagne()
            case 3:
                marquer_campagne()
            case 4:
                print("A la prochaine")
            case _:
                print("entrez uniquement les valeurs entre (1-4)!!")

#3eme bonus ajouter un point de collecte
def ajouter_point_collecte():
    global id_point_collecte
    print("**********************Ajouter un point de collecte**********************")
    adresse = input("entrez l'adresse du point de collecte : ")
    quartier = ""
    while quartier not in quartierscouvert:
        quartier = input("entrez le quartier du point de collecte (Mermoz/Fann/Ouakam/Yoff) : ").capitalize()
        if quartier not in quartierscouvert:
            print("entrez l'un de ses quatres quartiers disponibles")
            print("quartier disponible : Mermoz, Fann, Ouakam, Yoff ")
    print(f"quartier {quartier} accepte avec succes")
    point_collecte_data = {
        "id": id_point_collecte,
        "adresse": adresse,
        "quartier": quartier
    }
    points_collecte.append(point_collecte_data)
    id_point_collecte += 1
    print("\n Point de collecte ajoute avec succes")


def afficher_point_collecte():
    print("Affichage des points de collecte")
    if not points_collecte:
        print("aucun point de collecte enregistre")
        return
    for point in points_collecte:
        print(f'{point["id"]}. {point["adresse"]} - {point["quartier"]}')


def calculer_quantite_dechets():
    print("**********************Calculer la quantite de dechets**********************")
    if not menages:
        print("il y a aucun menage")
        return
    list_zone = {}
    for zone in quartierscouvert.keys():
        list_zone[zone] = 0
    for menage in menages:
        for point in points_collecte:
            if menage["quartier"] == point["quartier"]:
                list_zone[menage["quartier"]] += 1
        if list_zone[menage["quartier"]] > 0:
            print(f'{menage["quartier"]}: {list_zone[menage["quartier"]]} menages')
    
    print("\nQuantite de dechets par zone :")
    for zone, nb in list_zone.items():
        print(f"{zone}: {nb} menages")
        
        if nb <= 2:
            print("la quantite de dechets est faible")
        elif nb <= 5:
            print("la quantite de dechets est moyenne")
        elif nb <= 10:
            print("la quantite de dechets est elevee")
        else:
            print("la quantite doit etre videe a tout prix")

def menu_points():
    choix = 0
    while choix != 4:
        print("***************************POINTS DE COLLECTE***************************")
        print("1. Ajouter un point de collecte")
        print("2. Afficher les points de collecte")
        print("3. Calculer la quantite de dechets")
        print("4. Quitter")
        choix = int(input("entrez votre choix : "))
        if choix == 1:
            ajouter_point_collecte()
        elif choix == 2:
            afficher_point_collecte()
        elif choix == 3:
            calculer_quantite_dechets()
        elif choix == 4:
            print("A la prochaine")
        else:
            print("entrez uniquement les valeurs entre (1-4)!!")