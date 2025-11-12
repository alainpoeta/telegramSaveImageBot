# Telegram Save Image Bot

Bot Telegram per salvare immagini e messaggi, sviluppato con Django e python-telegram-bot.

## Setup

### 1. Installare le dipendenze

```bash
pip install -r requirements.txt
```

### 2. Configurare le variabili d'ambiente

Copia il file `.env.example` in `.env` e configura le tue variabili:

```bash
cp .env.example .env
```

Modifica il file `.env` con i tuoi valori:

```env
# Django Settings
SECRET_KEY=<genera-una-chiave-segreta-sicura>
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Telegram Bot
TELEGRAM_BOT_TOKEN=<il-tuo-token-del-bot-telegram>
```

**Come ottenere il token del bot Telegram:**
1. Apri Telegram e cerca @BotFather
2. Invia il comando `/newbot` o usa un bot esistente
3. Segui le istruzioni per ottenere il token API

**Come generare una SECRET_KEY sicura per Django:**
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

### 3. Migrare il database

```bash
cd save_image_bot
python manage.py migrate
```

### 4. Avviare il bot

```bash
python save_image_bot/image_bot/image_bot_main.py
```

## Comandi disponibili

- `/start` - Messaggio di benvenuto
- `/help` - Mostra i comandi disponibili
- `/random` - Risposta random (pic)
- `/randomvideo` - Risposta random (video)
- `/caso` - Comando di test

## Struttura del progetto

```
telegramSaveImageBot/
├── .env                    # File di configurazione (da creare)
├── .env.example            # Template per le variabili d'ambiente
├── .gitignore             # File da ignorare in git
├── requirements.txt        # Dipendenze Python
├── README.md              # Questo file
└── save_image_bot/        # Progetto Django
    ├── manage.py          # Script di gestione Django
    ├── save_image_bot/    # Configurazione Django
    │   └── settings.py    # Impostazioni Django
    └── image_bot/         # App principale
        └── image_bot_main.py  # Codice del bot Telegram
```

## Note di sicurezza

- **NON committare mai** il file `.env` nel repository
- **NON condividere mai** il token del bot o la SECRET_KEY
- In produzione, imposta `DEBUG=False` nel file `.env`
- Configura correttamente `ALLOWED_HOSTS` per la produzione

## Sviluppo

Il progetto è stato aggiornato con le seguenti migliorie:
- ✅ Variabili d'ambiente per segreti e configurazioni
- ✅ API aggiornate di python-telegram-bot (v13+)
- ✅ MIDDLEWARE aggiornato per Django moderno
- ✅ .gitignore completo per proteggere file sensibili
- ✅ Gestione sicura delle configurazioni
