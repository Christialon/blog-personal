from datetime import datetime
import os
from urllib.parse import quote_plus
import certifi
from flask import Flask, redirect, render_template, request, url_for
from pymongo import MongoClient

app = Flask(__name__)

usuario = "christianalvaradot_db_user"
password = quote_plus("m3k1BZKA91kd69Rv")
default_uri = f"mongodb+srv://{usuario}:{password}@cluster0.ao1ebj2.mongodb.net/?retryWrites=true&w=majority"
MONGO_URI = os.environ.get("MONGODB_URI") or default_uri

cliente = MongoClient(MONGO_URI, tlsCAFile=certifi.where())
db = cliente.blog_personal
coleccion_entradas = db.entradas


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        titulo = (request.form.get("titulo") or "").strip()
        contenido = (request.form.get("contenido") or "").strip()

        if titulo and contenido:
            coleccion_entradas.insert_one({
                "titulo": titulo,
                "contenido": contenido,
                "fecha": datetime.now().strftime("%d-%m-%Y"),
            })

        return redirect(url_for("home"))

    lista_entradas = list(coleccion_entradas.find({}, {"_id": 0}))
    return render_template("index.html", entradas=lista_entradas)


if __name__ == "__main__":
    app.run(debug=True)