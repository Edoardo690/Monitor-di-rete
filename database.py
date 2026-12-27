import sqlite3
import datetime
connection = sqlite3.connect("MioDatabase.db")
cursor = connection.cursor()
cursor.execute("""
       CREATE TABLE IF NOT EXISTS dispositivi (
           mac TEXT PRIMARY KEY,
           ip TEXT NOT NULL,
           nome TEXT ,
           nome_scelto TEXT,
           prima_visita DATETIME NOT NULL,
           ultima_visita DATETIME
       )
   """)
def addToTable(ip: str,mac: str,nome: str)-> bool:
    cursor.execute(
    "SELECT mac FROM dispositivi WHERE mac = ?",
    (mac,),
    )
    exists = cursor.fetchone()
    date = datetime.datetime.now()
    now = date.strftime("%Y-%m-%d %H:%M")
    if(exists is None):
        cursor.execute(
        "INSERT INTO dispositivi (mac, ip, nome, prima_visita, ultima_visita) VALUES (?, ?, ?, ?, ?)",
        (mac, ip, nome, now, now),
        )
        connection.commit()
        return True
    else:
        cursor.execute(
        "UPDATE dispositivi SET ultima_visita = ?, ip = ?, nome = COALESCE(?, nome) WHERE mac = ?",
        (now, ip, nome, mac),
        )
        connection.commit()
        return False
def trovaSpariti()->list:
    now = datetime.datetime.now()
    limit = now - datetime.timedelta(minutes=5)
    limit = limit.strftime("%Y-%m-%d %H:%M")
    cursor.execute(
    "SELECT mac, COALESCE(nome_scelto, nome), ip FROM dispositivi WHERE ultima_visita < ?",
    (limit, )
    )
    return cursor.fetchall()

def leggiDispositivi():
    connessione = sqlite3.connect("MioDatabase.db")
    cursore = connessione.cursor()
    cursore.execute("SELECT COALESCE(nome_scelto, nome), ip, mac, prima_visita, ultima_visita FROM dispositivi ORDER BY ultima_visita DESC")
    dispositivi = cursore.fetchall()
    connessione.close()
    return dispositivi

def modificaNome(nome: str, mac: str):
    connessione = sqlite3.connect("MioDatabase.db")
    cursore = connessione.cursor()
    cursore.execute("UPDATE dispositivi SET nome_scelto = ? WHERE mac = ?",(nome, mac))
    connessione.commit()
    connessione.close()

def sendName(mac: str):
    connessione = sqlite3.connect("MioDatabase.db")
    cursore = connessione.cursor()
    cursore.execute("SELECT COALESCE(nome_scelto, nome) FROM dispositivi WHERE mac = ?", (mac,))
    nome = cursore.fetchone()
    connessione.close()
    return nome[0]