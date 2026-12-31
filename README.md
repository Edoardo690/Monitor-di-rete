# Monitor di rete

Un programma in Python che controlla quali dispositivi sono collegati alla rete di casa, avvisa quando qualcosa cambia e mostra tutto in una pagina web. È un progetto nato per imparare a programmare.

## Cosa fa

- Cerca i dispositivi accesi nella rete, con una pausa di 60 secondi tra un controllo e l'altro.
- Trova il MAC address, il nome e il produttore di ogni dispositivo.
- Ricorda la prima e l'ultima volta che ogni dispositivo è stato visto.
- Scrive un avviso nel terminale quando un dispositivo è nuovo, sparisce (non risponde da più di 5 minuti) o torna.
- Mostra i dispositivi in una dashboard che si adatta anche agli schermi piccoli.

Dalla dashboard si può:

- vedere se un dispositivo è online o offline;
- cliccare sul nome per sceglierne uno più chiaro, usato poi anche negli avvisi;
- cliccare sull'indirizzo IP per controllare 8 porte comuni (SSH, DNS, HTTP, HTTPS, cartelle di Windows, telecamere, web alternativo, stampanti).

## Cosa serve

- Linux, con i comandi `ping` e `ip`
- Python 3.10 o più recente
- La libreria Flask

Il programma usa comandi di Linux, quindi così com'è non funziona su Windows. La versione per Windows, con le notifiche sul desktop, è nel primo commit del repository.

## Installazione

Su Ubuntu e Debian le librerie si installano in un ambiente virtuale, cioè una cartella separata dal Python di sistema. Se il comando `venv` non funziona, prima va installato il pacchetto `python3-venv`.

```
git clone https://github.com/Edoardo690/Monitor-di-rete.git
cd Monitor-di-rete
python3 -m venv ~/.venvs/monitor-rete
source ~/.venvs/monitor-rete/bin/activate
pip install flask
```

La scansione usa gli indirizzi `192.168.1.x`. Se la rete usa altri indirizzi, vanno cambiati in `scansione.py`.

## Come si usa

Il monitor e la dashboard sono due programmi separati. Vanno avviati in due terminali, dalla cartella del progetto. In ogni terminale va prima attivato l'ambiente virtuale:

```
source ~/.venvs/monitor-rete/bin/activate
```

Monitor:

```
python main.py
```

Dashboard:

```
flask --app dashboard run
```

Poi si apre http://127.0.0.1:5000 nel browser dello stesso computer. Per fermare un programma si preme `Ctrl+C`.

## Su un server, con accesso dal telefono

Il progetto gira su un server Ubuntu di casa: monitor e dashboard partono da soli e la dashboard si apre anche dal telefono. La configurazione del server non fa parte di questo repository, che contiene solo il programma.

Con il comando qui sopra la dashboard risponde solo al computer su cui gira. Per aprirla dagli altri dispositivi della rete di casa si avvia così:

```
flask --app dashboard run --host 0.0.0.0
```

Poi dal telefono, collegato alla stessa rete, si apre `http://` seguito dall'indirizzo IP del server e da `:5000`.

Il codice in questo repository non chiede una password: avviata così, chiunque sia nella stessa rete può vedere i dispositivi e cambiarne i nomi. La dashboard non va resa raggiungibile da internet.

## Limiti attuali

- Il codice della dashboard non prevede una password.
- Gli avvisi si leggono solo nel terminale del monitor.
- Il computer su cui gira il monitor non compare nell'elenco.
- Molti telefoni usano un MAC casuale: in quel caso il produttore non si può trovare e la dashboard mostra "Mac casuale".

## I file

| File | A cosa serve |
|---|---|
| `main.py` | Ripete il controllo della rete e manda gli avvisi |
| `ping.py` | Controlla se un indirizzo IP risponde |
| `scansione.py` | Prova tutti i 254 indirizzi della rete |
| `identita.py` | Trova MAC address e nome |
| `produttore.py` | Trova il produttore partendo dal MAC |
| `produttori.txt` | Elenco dei produttori, preso dal progetto Nmap |
| `database.py` | Salva e legge i dispositivi con SQLite |
| `notifiche.py` | Scrive gli avvisi nel terminale |
| `porte.py` | Controlla le porte aperte di un dispositivo |
| `dashboard.py` | Pagine web fatte con Flask |
| `templates/` | Le pagine HTML della dashboard |
| `static/` | Lo stile (CSS) della dashboard |

## Privacy

Il database `MioDatabase.db` contiene i dati della rete di casa, quindi non è incluso nel repository. Viene creato da solo al primo avvio.

Il programma va usato solo su reti proprie o con il permesso di chi le gestisce.
