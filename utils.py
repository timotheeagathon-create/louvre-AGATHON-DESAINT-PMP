import json
import os


#1 fait
def chemin(nom):
    return os.path.join("data", nom)
chemin("visiteurs.json")

#2 fait
def charger_fichier(nom):
    with open(chemin(nom), "r", encoding="utf-8") as f:
        return json.load(f)

print(charger_fichier("visiteurs.json"))


#3 a faire encore j'ai pas compris
def ecrire_json(donnees, nom):

#4 a faire encore aussi
def noter_au_journal(message):

#5 fait
def remplacer_rapport(contenu):
    os.makedirs("data", exist_ok=True)
    with open(chemin("rapport_final.txt"), "w", encoding="utf-8") as f:
        f.write(contenu)

