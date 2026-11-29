import math
from datetime import datetime



ambulances = []
historique = []


def calcul_distance(lat1, lon1, lat2, lon2):
    distance = math.sqrt(
        (lat1 - lat2) ** 2 +
        (lon1 - lon2) ** 2
    )

    return round(distance, 2)


def temps_arrivee(distance):


    temps = distance * 2

    return round(temps)


def ajouter_ambulance():

    print("\n===== AJOUT D'UNE AMBULANCE =====")

    immatriculation = input("Immatriculation : ")

    zone = input("Zone de couverture : ")

    latitude = float(input("Latitude : "))

    longitude = float(input("Longitude : "))


    ambulance = {

        "immatriculation": immatriculation,

        "zone": zone,

        "latitude": latitude,

        "longitude": longitude,

        "statut": "Disponible",

        "hopital": "Non défini"

    }


    ambulances.append(ambulance)


    print("Ambulance ajoutée avec succès.")



def afficher_ambulances():

    print("\n===== LISTE DES AMBULANCES =====")


    if len(ambulances) == 0:

        print("Aucune ambulance enregistrée.")

    else:

        for a in ambulances:

            print("-----------------------------")

            print("Immatriculation :", a["immatriculation"])

            print("Zone :", a["zone"])

            print("Position :", a["latitude"], ",", a["longitude"])

            print("Statut :", a["statut"])

            print("Hôpital :", a["hopital"])


def declarer_panne():

    print("\n===== DECLARATION DE PANNE =====")

    immat = input("Immatriculation de l'ambulance : ")

    for a in ambulances:

        if a["immatriculation"] == immat:

            a["statut"] = "En panne"

            print("Nouvelle position de la panne :")

            a["latitude"] = float(input("Latitude : "))

            a["longitude"] = float(input("Longitude : "))


            priorite = input(
                "Priorité (Urgence vitale / Transport simple) : "
            )


            panne = {

                "ambulance": immat,

                "date": datetime.now(),

                "priorite": priorite,

                "latitude": a["latitude"],

                "longitude": a["longitude"]

            }


            historique.append(panne)


            print("Panne enregistrée avec succès.")

            return


    print("Ambulance introuvable.")



def rechercher_relais():

    print("\n===== RECHERCHE D'UNE AMBULANCE RELAIS =====")


    immat = input("Ambulance en panne : ")


    ambulance_panne = None


    for a in ambulances:

        if a["immatriculation"] == immat:

            ambulance_panne = a



    if ambulance_panne is None:

        print("Ambulance non trouvée.")

        return



    disponibles = []


    for a in ambulances:


        if a["statut"] == "Disponible":


            d = calcul_distance(

                ambulance_panne["latitude"],

                ambulance_panne["longitude"],

                a["latitude"],

                a["longitude"]

            )


            disponibles.append((a, d))



    if len(disponibles) == 0:

        print("Aucune ambulance disponible pour le relais.")

        return



    # Trier les ambulances par distance

    disponibles.sort(key=lambda x: x[1])



    print("\nAmbulances disponibles à proximité :")


    numero = 1


    for a, d in disponibles:


        print(
            numero,
            ".",
            a["immatriculation"],
            "- Distance :",
            d,
            "km - Zone",
            a["zone"]
        )

        numero += 1



    plus_proche = disponibles[0]


    ambulance = plus_proche[0]

    distance = plus_proche[1]


    print("\nAMBULANCE DE RELAIS CONSEILLÉE :")

    print("Immatriculation :", ambulance["immatriculation"])

    print("Distance :", distance, "km")


    temps = temps_arrivee(distance)

    print("Temps d'arrivée estimé :", temps, "minutes")

def assigner_relais():

    print("\n===== ASSIGNATION DU RELAIS =====")

    immat = input("Immatriculation de l'ambulance relais : ")


    for a in ambulances:

        if a["immatriculation"] == immat:


            if a["statut"] == "Disponible":


                a["statut"] = "Relais en route"


                intervention = {

                    "ambulance": immat,

                   "date": datetime.now().strftime("%d/%m/%Y %H:%M"),

                    "action": "Relais assigné"

                }


                historique.append(intervention)


                print("Ambulance relais assignée.")

                print("Statut :", a["statut"])

                print("Temps d'arrivée estimé : 5 minutes")


            else:

                print("Cette ambulance n'est pas disponible.")


            return


    print("Ambulance introuvable.")


def modifier_statut():

    print("\n===== MODIFICATION DU STATUT =====")


    immat = input("Immatriculation : ")


    for a in ambulances:


        if a["immatriculation"] == immat:


            print("\nChoisir le nouveau statut :")

            print("1 - Disponible")

            print("2 - En intervention")

            print("3 - En panne")

            print("4 - En maintenance")

            print("5 - Relais en route")


            choix = input("Votre choix : ")



            if choix == "1":

                a["statut"] = "Disponible"


            elif choix == "2":

                a["statut"] = "En intervention"


            elif choix == "3":

                a["statut"] = "En panne"


            elif choix == "4":

                a["statut"] = "En maintenance"


            elif choix == "5":

                a["statut"] = "Relais en route"


            else:

                print("Choix invalide.")

                return



            print("Statut modifié avec succès.")

            return



    print("Ambulance introuvable.")



def afficher_historique():

    print("\n===== HISTORIQUE =====")


    if len(historique) == 0:

        print("Aucune intervention enregistrée.")


    else:

        for h in historique:

            print("---------------------")

            for cle, valeur in h.items():

                print(cle, ":", valeur)

ambulances.append({
    "immatriculation": "DK-789-AB",
    "zone": "Dakar Centre",
    "latitude": 14.70,
    "longitude": -17.45,
    "statut": "En intervention",
    "hopital": "Hôpital Principal"
})


ambulances.append({
    "immatriculation": "DK-456-CD",
    "zone": "Mbour",
    "latitude": 14.42,
    "longitude": -16.97,
    "statut": "Disponible",
    "hopital": "Hôpital de Mbour"
})
ambulances.append({
    "immatriculation": "DK-321-GH",
    "zone": "Saint-Louis",
    "latitude": 16.03,
    "longitude": -16.50,
    "statut": "Disponible",
    "hopital": "Hôpital de Saint-Louis"
})

ambulances.append({
    "immatriculation": "DK-012-EF",
    "zone": "Thiès",
    "latitude": 14.79,
    "longitude": -16.93,
    "statut": "Disponible",
    "hopital": "Hôpital de Thiès"
})


ambulances.append({
    "immatriculation": "DK-999-AA",
    "zone": "Dakar Nord",
    "latitude": 14.76,
    "longitude": -17.39,
    "statut": "Disponible",
    "hopital": "Hôpital Pikine"
})




while True:

    print("\n================================")
    print("   SYSTEME SAMU - RELAIS AMBULANCE")
    print("================================")

    print("1 - Enregistrer une ambulance")

    print("2 - Afficher les ambulances")

    print("3 - Déclarer une panne")

    print("4 - Rechercher une ambulance relais")

    print("5 - Assigner une ambulance relais")

    print("6 - Modifier un statut")

    print("7 - Afficher l'historique")

    print("8 - Quitter")


    choix = input("\nVotre choix : ")



    if choix == "1":

        ajouter_ambulance()



    elif choix == "2":

        afficher_ambulances()



    elif choix == "3":

        declarer_panne()



    elif choix == "4":

        rechercher_relais()



    elif choix == "5":

        assigner_relais()



    elif choix == "6":

        modifier_statut()



    elif choix == "7":

        afficher_historique()



    elif choix == "8":

        print("Fin du programme.")

        break



    else:

        print("Choix invalide. Veuillez réessayer.")