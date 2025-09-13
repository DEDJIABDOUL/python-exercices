import datetime as dt
import random
import string

print("=== Bienvenue dans les Exercices Python ===\n")


# -------------------------------
# Exercice 1 : Convertisseur temperature

def convert_temperature():
    celsius = input("Entrez la température en °C : ")
    try:
        celsius = float(celsius)
        fahrenheit = (celsius * 9 / 5) + 32
        print(f"{celsius}°C = {fahrenheit:.2f}°F")
    except ValueError:
        print("Erreur : entrez une valeur numérique valide.")


# -------------------------------
# Exercice 2 : Calcul d’âge

def calcul_age():
    nom = input("Votre nom : ")
    date_str = input("Votre date de naissance (aaaa-mm-dd) : ")
    try:
        birthdate = dt.datetime.strptime(date_str, "%Y-%m-%d").date()
        today = dt.date.today()
        years = today.year - birthdate.year
        if (today.month, today.day) < (birthdate.month, birthdate.day):
            years -= 1
        print(f"{nom}, vous êtes né le {birthdate.strftime('%d/%m/%Y')} et vous avez {years} ans.")
    except ValueError:
        print("Erreur : format de date invalide. Utilisez aaaa-mm-dd.")


# -------------------------------
# Exercice 3 : mot de passe simple

def cacher_mot_de_passe():
    mdp = input("Entrez un mot de passe : ")
    print("Mot de passe enregistré :", "*" * len(mdp))


# -------------------------------
# Exercice 4 : facture d’électricité

def facture_electricite():
    kwh = input("Entrez votre consommation en kWh : ")
    prix_par_kwh = 150
    try:
        kwh = float(kwh)
        total = kwh * prix_par_kwh
        print(f"Consommation : {kwh} kWh --> Facture = {total} FCFA")
    except ValueError:
        print("Erreur : veuillez entrer un nombre valide.")


# -------------------------------
# Exercice 5 : 

def todo_list():
    print("\n=== Gestionnaire de Tâches ===")
    taches = []
    while True:
        tache = input("Ajouter une tâche (ou 'stop' pour quitter) : ")
        if tache.lower() == "stop":
            break
        taches.append({"nom": tache, "fait": False})

    print("\n Liste des tâches :")
    for i, t in enumerate(taches, start=1):
        print(f"{i}. {t['nom']} - {'Fait' if t['fait'] else 'non fait'}")


# -------------------------------
# Exercice 6 : mot de passe 

def generer_mot_de_passe():
    longueur = input("Longueur du mot de passe souhaitée : ")
    try:
        longueur = int(longueur)
        caracteres = string.ascii_letters + string.digits
        mot_de_passe = "".join(random.choice(caracteres) for _ in range(longueur))
        print("Mot de passe généré :", mot_de_passe)
    except ValueError:
        print("Erreur : entrez un nombre valide.")


# -------------------------------
# Exercice 7 : 

def analyse_texte():
    texte = input("Entrez une phrase : ")
    mots = texte.split()
    nb_mots = len(mots)
    mot_plus_long = max(mots, key=len) if mots else ""
    print(f"Nombre de mots : {nb_mots}, Mot le plus long : '{mot_plus_long}'")


# -------------------------------
# Exercice 8 : 
def gestion_notes():
    notes = {}
    while True:
        nom = input("Nom de l’étudiant (ou 'stop' pour finir) : ")
        if nom.lower() == "stop":
            break
        try:
            note = float(input(f"Note de {nom} : "))
            notes[nom] = note
        except ValueError:
            print("Erreur : entrez une note numérique.")

    if notes:
        moyenne = sum(notes.values()) / len(notes)
        meilleur = max(notes, key=notes.get)
        print(f"\nMoyenne de la classe : {moyenne:.2f}")
        print(f"Meilleur étudiant : {meilleur} ({notes[meilleur]})")
    else:
        print("Aucune note enregistrée.")


# -------------------------------
# Exercice 9 :  caisse 

def caisse():
    produits = []
    while True:
        nom = input("Nom du produit (ou 'stop' pour terminer) : ")
        if nom.lower() == "stop":
            break
        try:
            prix = float(input(f"Prix de {nom} : "))
            produits.append((nom, prix))
        except ValueError:
            print("Erreur : entrez un prix numérique.")

    if produits:
        total = sum(prix for _, prix in produits)
        produit_cher = max(produits, key=lambda x: x[1])
        print(f"\nTotal : {total} FCFA")
        print(f"Produit le plus cher : {produit_cher[0]} ({produit_cher[1]} FCFA)")
    else:
        print("Aucun produit ajouté.")


# -------------------------------
# Exercice 10 : Autorisation

def connexion():
    users = {"admin": "1234", "user": "abcd"}
    essais = 3
    while essais > 0:
        username = input("Nom d’utilisateur : ")
        password = input("Mot de passe : ")
        if username in users and users[username] == password:
            print("Connexion réussie !")
            return
        else:
            essais -= 1
            print(f"Identifiants incorrects. Il reste {essais} essais.")
    print("Accès refusé.")


# -------------------------------
# Menu principal
# -------------------------------
def menu():
    exercices = {
        "1": convert_temperature,
        "2": calcul_age,
        "3": cacher_mot_de_passe,
        "4": facture_electricite,
        "5": todo_list,
        "6": generer_mot_de_passe,
        "7": analyse_texte,
        "8": gestion_notes,
        "9": caisse,
        "10": connexion,
    }

    while True:
        print("\n=== MENU ===")
        for i in range(1, 11):
            print(f"{i}. Exercice {i}")
        print("0. Quitter")

        choix = input("Choisissez un exercice : ")
        if choix == "0":
            print("Au revoir !")
            break
        elif choix in exercices:
            print(f"\n--- Exercice {choix} ---")
            exercices[choix]()
        else:
            print("Choix invalide, réessayez.")


if __name__ == "__main__":
    menu()
