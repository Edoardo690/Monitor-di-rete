import socket
from concurrent.futures import ThreadPoolExecutor

servizioPorta = {22: "SSH",53 : "DNS", 80 : "HTTP", 443 : 
"HTTPS", 445 : "cartelleWindows", 554 : "telecamere", 8080 : "web_alternativo", 9100 : "stampante"}
def porte(ip: str, porta: int)-> bool:
    connection = (ip, porta)
    newSocket = socket.socket()
    newSocket.settimeout(1)
    risultato = newSocket.connect_ex(connection)
    newSocket.close()
    if (risultato == 0):
        return True
    return False
def porte_aperte(ip: str)-> list:
    open_doors = []
    with ThreadPoolExecutor(max_workers=50) as executor:
        risultati = executor.map(porte, [ip]*len(servizioPorta), servizioPorta.keys())
    for porta, trovato in zip(servizioPorta.keys(), risultati):
        if(trovato):
            open_door = (porta, servizioPorta[porta])
            open_doors.append(open_door)
    return open_doors
if(__name__ == '__main__'):
    print(porte_aperte("192.168.1.1"))