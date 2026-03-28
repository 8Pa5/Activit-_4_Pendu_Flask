from flask import Flask, render_template, session, request, redirect
from pendu import Pendu

import os


# On crée l'application
app = Flask("MonApplication")
app.secret_key = os.urandom(32)


#Route de base : Page d'accueil
@app.route("/")
def index():
  session["etat_du_jeu"] = Pendu.initialiser("Magic",6)

  return redirect("/jeu")

@app.route("/jeu")
def jeu():

  return render_template('index.html', data = session["etat_du_jeu"])


  
# On lance l'application
app.run("0.0.0.0","3904", debug=True)