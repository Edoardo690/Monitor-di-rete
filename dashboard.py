from flask import Flask, render_template, request
import database
import datetime
from produttore import produttoreDaMac
from porte import porte_aperte
app = Flask(__name__)

@app.route("/")
def home():
    now = datetime.datetime.now()
    limit = now - datetime.timedelta(minutes=5)
    limit = limit.strftime("%Y-%m-%d %H:%M")
    dispositivi = database.leggiDispositivi()
    produttoreDispositivo = {}
    for dispositivo in dispositivi:
        produttoreDispositivo[dispositivo[2]] = produttoreDaMac(dispositivo[2])
    return render_template('index.html', dispositivi=dispositivi, limit=limit, produttoreDispositivo=produttoreDispositivo)
@app.route("/porte/<ip>")
def porte(ip: str):
    dispositivi = database.leggiDispositivi()
    ip_valido = False
    for dispositivo in dispositivi:
        if(ip == dispositivo[1]):
            ip_valido = True
    if(not ip_valido):
        return "Ip non valido"
    return render_template("porte.html", lista_porte_aperte=porte_aperte(ip), ip=ip)
@app.route("/nome/<mac>", methods=['GET', 'POST'])
def nome(mac:str):
    dispositivi = database.leggiDispositivi()
    mac_valido = False
    for dispositivo in dispositivi:
        if(mac == dispositivo[2]):
            mac_valido = True
    if(not mac_valido):
        return "mac non valido"
    if request.method == 'POST':
        nome = (request.form['new_name']).strip() or None
        database.modificaNome(nome, mac)
        return app.redirect("/") 
    else:
        return render_template("nome.html")
        
    
    