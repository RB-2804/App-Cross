import sqlite3
import qrcode

def requete(r):
    """
    E : r est de type str / la requete a éxécuter
    S : reponse est une liste de tuple / le résultat de la requete
    """
    connexion = sqlite3.connect("BDD.db")
    curseur = connexion.cursor()

    curseur.execute(r)

    reponse = curseur.fetchall()
    connexion.close()

    return reponse

id_eleves = requete("SELECT id_eleves FROM eleves")
#print(id_eleves)

prenom_eleves = requete("SELECT nom FROM eleves ")
#print(prenom_eleves)

for i in range(len(id_eleves)):
    img = qrcode.make(id_eleves[i][0])
    #print(id_eleves[i][0])
    img.save(f"{prenom_eleves[i][0]}.png")
    i = i + 1
