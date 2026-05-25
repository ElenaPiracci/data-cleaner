# 🧹 Data Cleaner

Uno strumento Python per pulire file CSV ed Excel.
Disponibile sia con interfaccia grafica che da terminale.

## Funzionalità

- Rimozione righe duplicate
- Eliminazione righe e colonne vuote
- Rimozione spazi bianchi dal testo
- Normalizzazione nomi colonne
- Gestione valori mancanti (media, mediana, zero)
- Modalità MySQL: rimozione accenti, caratteri speciali e newline per importazione diretta in MySQL

## Installazione

Assicurati di avere Python 3.10 o superiore, poi installa le dipendenze:

pip install -r requirements.txt

## Download 

### Metodo 1 - Scarica lo zip ( consigliato se non usi Git )
1. Clicca il pulsante verde "Code" in alto a destra
2. 2 Clicca "Download ZIP"
3. Decomprimi il file scaricato

## Utilizzo

### Modalità MySQL
Attiva questa modalità se vuoi importare file puliti in MySQL.
Rimuove automaticamente accenti, apostrofi, vigolette e newline.

GUI: spunta "Modalità MySQL" prima di premere "Pulisci il file"
CLI: aggiungi --mysql-mode al comando

### Interfaccia grafica
python3 gui/app.py

### Terminale
python3 cli/clean.py --file tuofile.csv
