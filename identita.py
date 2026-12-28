import subprocess
import socket
def tabellaMac()-> dict:
    commandArp = ['ip', '-4', 'neigh']
    dictMac = {}
    arpRun = subprocess.run(commandArp, capture_output=True, text=True)
    text  = arpRun.stdout
    lines = text.splitlines()
    for line in lines:
        listIp = line.split()
        if("lladdr" in listIp):
            dictMac[listIp[0]] = listIp[4].replace(':','-')
    return dictMac

def nomeDispositivo(ip: str)->str | None:
    try:
        nome = socket.gethostbyaddr(ip)
    except(OSError):
        return None
    return nome[0]