# 🧹 Data Cleaner

Uno strumento Python per pulire file CSV ed Excel.
Disponibile sia con interfaccia grafica che da terminale.

## Funzionalità

- Rimozione righe duplicate
- Eliminazione righe e colonne vuote
- Rimozione spazi bianchi dal testo
- Normalizzazione nomi colonne
- Gestione valori mancanti (media, mediana, zero)

## Installazione

Assicurati di avere Python 3.10 o superiore, poi installa le dipendenze:

pip install -r requirements.txt

## Utilizzo

### Interfaccia grafica
python3 gui/app.py

### Terminale
python3 cli/clean.py --file tuofile.csv