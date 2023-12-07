#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@author: ad
"""

import sqlite3

db = "BDD.db"

with open('liste.csv', 'r') as f :
    reader = csv.reader(f,delimiter=';')
    liste = list(reader)

#print(listeeleves[:10])

conn = sqlite3.connect(db)   
cur = conn.cursor() 
cur.execute("SELECT nom FROM eleves ;")
print(cur.fetchall())


for i in range(len (liste)) :
    
    cur = conn.cursor() 
    print((liste[i][0] ))
    #cur.execute("INSERT INTO eleves (nom, classe) VALUES (?, ?) ;", (liste[i][0], liste[i][1], ))
    cur.execute("INSERT INTO participe (id_course,id_eleves) VALUES ((SELECT id_course FROM course),(SELECT id_eleves FROM eleves) ) ;")
    #cur.execute("INSERT INTO participe ((id_course,id_eleves) VALUES ("+course+", ) ;") <-- Il faudra faire une autre remplissageTableCourse.py qui remplie la table directement avec la BDD

    
    conn.commit()
    cur.close()
 
conn.close()

    
