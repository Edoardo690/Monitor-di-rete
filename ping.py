import subprocess

def ping(ip: str)-> bool:
    commandPing = ['ping', '-c','1', '-W', '0.5', ip]
    pingRun = subprocess.run(commandPing, capture_output=True, text=True)
    text  = pingRun.stdout
    if("ttl=" in text):
        return True
    return False