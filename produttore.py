def dizMac():
    dizionarioMac = {}
    with open("produttori.txt", "r", encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if('#' not in line):
                line = line.split(maxsplit=1)
                dizionarioMac[line[0]] = line[1] 
    return dizionarioMac
dizionarioMac = dizMac()
def produttoreDaMac(mac: str)-> str:
    if(mac[1] == '2' or mac[1] == '6' or mac[1] == 'a' or mac[1] == 'e'):
        return "Mac casuale"
    mac = mac.upper()
    mac = mac.replace("-","")
    mac = mac[:6]
    return dizionarioMac.get(mac) or "Produttore sconosciuto"