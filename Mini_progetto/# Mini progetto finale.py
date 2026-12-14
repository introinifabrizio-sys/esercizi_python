# Mini progetto finale

import requests 
import sqlite3

connect= sqlite3.connect ("progetto_API.db")
cursore= connect.cursor()

cursore.execute("CREATE TABLE IF NOT EXISTS Utenti ( Id INTEGER PRIMARY KEY, Name TEXT,  Phone TEXT, email TEXT,  City TEXT, Zip_code TEXT)");
cursore.execute("CREATE TABLE IF NOT EXISTS Post( Id INTEGER PRIMARY KEY, UserId INTEGER, title TEXT, Body TEXT)")

risposta= requests.get("https://jsonplaceholder.typicode.com/users")

for i in risposta.json():
    cursore.execute ("INSERT OR IGNORE INTO Utenti (Id, Name, Phone, Email, City, Zip_code) VALUES (?,?,?,?,?,?)", (i["id"], i ["name"], i["phone"], i["email"], i["address"]["city"],i["address"]["zipcode"]))

connect.commit()

post= requests.get ("https://jsonplaceholder.typicode.com/posts")

for e in post.json():
    cursore.execute ("INSERT OR IGNORE INTO Post (Id, UserId, title, Body) VALUES (?,?,?,?)", (e ["id"],e ["userId"], e ["title"], e ["body"]))

connect.commit()

cursore.execute ("SELECT Utenti.Name, Utenti. Phone, Post.title, Post.Body FROM Utenti JOIN Post ON Utenti.id =Post.UserID;")
risultati = cursore.fetchall()
print(risultati)