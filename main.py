from scansione import ipPresentiRete
from identita import tabellaMac, nomeDispositivo
from concurrent.futures import ThreadPoolExecutor
from notifiche import notifica
import time
import database
setMancanti = set()
def controllaRete():
    dispositivi = []
    listIp = ipPresentiRete()
    dictMac = tabellaMac()
    with ThreadPoolExecutor(max_workers=50) as executor:
        nomi = executor.map(nomeDispositivo, listIp)
    for ip, nome in zip(listIp, nomi):
        mac = dictMac.get(ip)
        dispositivo = {"ip": ip, "mac" : mac, "nome" : nome}
        dispositivi.append(dispositivo)
        if(mac != None):
            nuovo = database.addToTable(ip, mac, nome)
            nomeMostrato = database.sendName(mac) or "Dispositivo sconosciuto"
            if(nuovo):
                print(f"Nuovo dispositivo! :{dispositivo}")
                notifica("Nuovo dispositivo in rete", f"{nomeMostrato} si è collegato con indirizzo IP: {ip}")
            if(mac in setMancanti):
                setMancanti.remove(mac)
                print(f"Dispositivo: {dispositivo}, tornato")
                notifica("Dispositivo tornato", f"{nomeMostrato} è di nuovo in rete con indirizzo IP: {ip}")
    for mancanti in database.trovaSpariti():
        if (mancanti[0] not in setMancanti):
            print(f"Nuovo dispositivo mancante: {mancanti[0]}")
            setMancanti.add(mancanti[0])
            nomeMostrato = mancanti[1] or "Dispositivo sconosciuto"
            notifica("Dispositivo sparito", f"{nomeMostrato} non risponde più, ultimo IP: {mancanti[2]}")
while True:
    controllaRete()
    time.sleep(60)