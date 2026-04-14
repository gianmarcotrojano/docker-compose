from flask import Flask
import datetime

app = Flask(__name__)

class Orologio:
    def __init__(self):
        # In un contesto web, di solito leggiamo l'ora del sistema
        pass

    def formatta_ora(self):
        # Restituisce l'ora attuale nel formato richiesto 00:00:00
        adesso = datetime.datetime.now()
        return adesso.strftime("%H:%M:%S")

@app.route('/')
def home():
    orologio = Orologio()
    ora_corrente = orologio.formatta_ora()
    return f"<h1>Orologio Python in Docker</h1><p>Orario attuale: {ora_corrente}</p>"

if __name__ == '__main__':
    # host='0.0.0.0' è fondamentale per Docker per accettare connessioni esterne
    app.run(host='0.0.0.0', port=5000)