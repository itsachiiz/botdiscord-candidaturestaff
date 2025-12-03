# Discord Bot – Candidature System

Bot Discord progettato per inviare link alle candidature e gestire comandi semplici tramite Slash Commands.
Il bot è costruito con **discord.py** e supporta comandi per inviare rapidamente i link ai moduli di candidatura (Developer, Staff, Media, ecc.).

## 🚀 Funzionalità
- Slash command dedicati per inviare i link delle candidature.
- Risposte pulite e immediate tramite `interaction.response.send_message`.
- Sincronizzazione automatica dei comandi con il server.
- Codice semplice e facilmente estendibile.

## 📦 Requisiti
- Python 3.10 o superiore
- Libreria `discord.py`
- Libreria `python-dotenv`

Installazione librerie:
```bash
pip install -r requirements.txt
```

## 📁 Struttura del Progetto
```text
DiscordBot/
  ├── main.py
  ├── README.md
  ├── .env.example
  └── requirements.txt
```

## ⚙️ Configurazione

1. Rinomina il file `.env.example` in `.env`
2. Apri `.env` e inserisci il token del tuo bot Discord:

```env
DISCORD_TOKEN=il_tuo_token_qui
```

3. Assicurati di **non condividere mai** il file `.env` pubblicamente.

## 🧩 Comandi Disponibili

- `/candidaturamedia`  
  Invia il link per la candidatura media.

- `/candidaturastaff`  
  Invia il link per la candidatura staff.

- `/candidaturadeveloper`  
  Invia il link per la candidatura developer.

Puoi modificare i link dei form direttamente nel file `main.py`.

## ▶️ Avvio del Bot

Una volta configurato il file `.env`, avvia il bot con:

```bash
python main.py
```

oppure su Windows:

```bash
py main.py
```

## 🛡️ Note Importanti

- Non pubblicare mai il tuo token su GitHub o in screenshot.
- Se il token è stato esposto, rigeneralo dal [Discord Developer Portal].
- Usa il file `.env` per tenere al sicuro le credenziali.

