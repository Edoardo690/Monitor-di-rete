# Monitor di rete

Un programma in Python che controlla quali dispositivi sono collegati alla rete di casa, avvisa quando qualcosa cambia e mostra tutto in una pagina web. È un progetto nato per imparare a programmare.

## Cosa fa

- Cerca i dispositivi accesi nella rete ogni 60 secondi circa.
- Trova il MAC address, il nome e il produttore di ogni dispositivo.
- Ricorda la prima e l'ultima volta che ogni dispositivo è stato visto.
- Manda una notifica di Windows quando un dispositivo è nuovo, sparisce o torna.
- Mostra i dispositivi in una dashboard, dove si può scegliere un nome per ognuno e controllare alcune porte aperte.

## Cosa serve

- Windows
- Python 3.10 o più recente
- Le librerie Flask e Windows-Toasts:

```
pip install flask windows-toasts
```

## Come si usa

Il monitor e la dashboard sono due programmi separati. Vanno avviati in due terminali, dalla cartella del progetto.

Monitor:

```
python main.py
```

Dashboard:

```
flask --app dashboard run
```

Poi si apre http://127.0.0.1:5000 nel browser.

La scansione usa gli indirizzi `192.168.1.x`. Se la rete usa altri indirizzi, vanno cambiati in `scansione.py`.

## I file

| File | A cosa serve |
|---|---|
| `main.py` | Ripete il controllo della rete e manda gli avvisi |
| `ping.py` | Controlla se un indirizzo IP risponde |
| `scansione.py` | Prova tutti gli indirizzi della rete |
| `identita.py` | Trova MAC address e nome |
| `produttore.py` | Trova il produttore partendo dal MAC |
| `produttori.txt` | Elenco dei produttori, preso dal progetto Nmap |
| `database.py` | Salva e legge i dispositivi con SQLite |
| `notifiche.py` | Mostra le notifiche di Windows |
| `porte.py` | Controlla le porte aperte di un dispositivo |
| `dashboard.py` | Pagine web fatte con Flask |

## Privacy

Il database `MioDatabase.db` contiene i dati della rete di casa, quindi non è incluso nel repository. Viene creato da solo al primo avvio.

Il programma va usato solo su reti proprie o con il permesso di chi le gestisce.
