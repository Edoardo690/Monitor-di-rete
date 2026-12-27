from ping import ping
from concurrent.futures import ThreadPoolExecutor

def ipPresentiRete()-> list:
    indirizzi = []
    presenti = []
    for i in range(1, 255):
        ip = "192.168.1."+str(i)
        indirizzi.append(ip)
    with ThreadPoolExecutor(max_workers=50) as executor:
        risultati = executor.map(ping, indirizzi)
    for ip, trovato in zip(indirizzi, risultati):
        if(trovato):
            presenti.append(ip)
    return presenti