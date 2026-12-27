import subprocess

def ping(ip: str)-> bool:
    commandPing = ['ping', '/n','1', '/w', '500', ip]
    pingRun = subprocess.run(commandPing, capture_output=True, text=True)
    text  = pingRun.stdout
    if("TTL" in text):
        return True
    return False