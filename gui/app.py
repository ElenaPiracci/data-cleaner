# Questo file gestisce l'interfaccia grafica (GUI)
# Permette di usare il programma con una finestra con pulsanti
# senza dover usare il terminale
# Si avvia con: python3 gui/app.py

import tkinter as tk 
from tkinter import ttk, filedialog, messagebox
import sys

# Aggiunge la cartella principale al path così Python trova i moduli core
sys.path.insert(0, ".")

from core.file_io import load_file, save_file, build_output_path
from core.cleaner import clean

# App eredita da tk.Tk che è la finestra principale di tkinter
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Data Cleaner")
        # False, False significa che la finestra non è rimidensionabile 
        self.resizable(False, False)
        # Chiama il metodo che costruisce l'interfaccia grafica 
        self.build_ui()

    def build_ui(self):
        # pad è un dizionario con i margini da applicare ai componenti 
        pad = {"padx": 12, "pady": 6}

        # -- Sezione selezione file --
        # LabelFrame è un riquadro con un titolo
        file_frame = ttk.LabelFrame(self,text="File", padding=8)
        file_frame.grid(row=0, column=0, columnspan=2, sticky="ew", **pad)

        # -- Sezione opzioni di pulizia -- 
        opts_frame = ttk.LabelFrame(self, text="Opzioni", padding=8)
        opts_frame.grid(row=1, column=0, sticky="nsew", **pad)

        # -- Sezione valori mancanti --
        missing_frame = ttk.LabelFrame(self, text="Valori mancanti", padding=8)
        missing_frame.grid(row=1, column=1, sticky="nsew", **pad)

        # -- Pulsante pulizia -- 
        # columnspan=2 significa che il pulsante occupa due colonne
        ttk.Button(self, text="Pulisci file", command=self._run).grid(row=2, column=0, columnspan=2, pady=10)

        # StringVar contiene la strategia scelta dall'utente
        # "none" significa che non fa nulla con i valori mancanti
        self.fill_var = tk.StringVar(value="none")

        # Radiobutton permette di scegliere una sola opzione tra quelle disponibili
        # tutte le opzioni sono collegate alla stessa variabile fill_var
        ttk.Radiobutton(missing_frame, text="Non fare nulla", variable=self.fill_var, value="none").grid(row=0, column=0, sticky="w")
        ttk.Radiobutton(missing_frame, text="Riempi i valori vuoti con la media del totale", variable=self.fill_var, value="mean").grid(row=1, column=0, sticky="w")
        ttk.Radiobutton(missing_frame, text="Riempi i valori vuoti con la mediana", variable=self.fill_var, value="median").grid(row=2, column=0, sticky="w")
        ttk.Radiobutton(missing_frame, text="Riempi i valori vuoti con ZERO", variable=self.fill_var, value="zero").grid(row=3, column=0, sticky="w")

        # BooleanVar è una variabile tkinter che contiene True o False
        # value=True significa che la checkbox è spuntata di default
        self.opt_dedup = tk.BooleanVar(value=True)
        self.opt_empty_rows = tk.BooleanVar(value=True)
        self.opt_empty_cols = tk.BooleanVar(value=True)
        self.opt_strip = tk.BooleanVar(value=True)
        self.opt_headers = tk.BooleanVar(value=True)
        # La modalità MySQL è disattivata di default
        self.opt_mysql = tk.BooleanVar(value=False)

        # Checkbutton è una checkbox collegata alla BooleanVar corrispondente
        # quando la spunti la variabile diventa True, quando la deselezioni False
        ttk.Checkbutton(opts_frame, text="Rimuovi duplicati", variable=self.opt_dedup).grid(row=0, column=0, sticky="w")
        ttk.Checkbutton(opts_frame, text="Rimuovi righe vuote", variable=self.opt_empty_rows).grid(row=1, column=0, sticky="w")
        ttk.Checkbutton(opts_frame, text="Rimuovi colonne vuote", variable=self.opt_empty_cols).grid(row=2, column=0, sticky="w")
        ttk.Checkbutton(opts_frame, text="Taglia spazi bianchi in eccesso", variable=self.opt_strip).grid(row=3, column=0, sticky="w")
        ttk.Checkbutton(opts_frame, text="Normalizza colonne", variable=self.opt_headers).grid(row=4, column=0, sticky="w")
        ttk.Checkbutton(opts_frame, text="Modalità MySQL", variable=self.opt_mysql).grid(row=5, column=0, sticky="w")

        # StringVar() è una variabile tkinter che contiene una stringa
        # è collegata al campo di testo e si aggiorna automaticamente 
        self.input_var = tk.StringVar()
        # Entry è il campo di testo dove appare il percorso del file 
        ttk.Entry(file_frame, textvariable=self.input_var, width=50).grid(row=0, column=0, padx=(0, 6))
        # Button chiama _browse_input quando viene cliccato
        ttk.Button(file_frame, text="Scegli file...", command=self._browse_input).grid(row=0,column=1)

        ttk.Label(file_frame, text="Salva come:").grid(row=1, column=0, sticky="w", pady=(6, 0))
        self.output_var = tk.StringVar()
        ttk.Entry(file_frame,textvariable=self.output_var, width=50).grid(row=2, column=0, padx=(0, 6))
        ttk.Button(file_frame, text="Scegli destinazione del file...", command=self._browse_output).grid(row=2, column=1)


    def _browse_input(self):
        # askopenfilename apre la finestra di sistema per scegiere un file 
        # filetypes filtra i file mostrati er formato
        path = filedialog.askopenfilename(
            title= "Scegli il file",
            filetypes=[("File supportati", "*.csv *.xlsx *.xls")]
        )
        if path:
            # Salva il percorso scelto nella variabile collegata al campo di testo
            self .input_var.set(path)

    def _browse_output(self):
        # asksaveasfilename apre la finestra di sistema pe scegliere dove salvare
        path = filedialog.asksaveasfilename(
            title="Salva file pulito",
            filetypes=[("CSV", "*.csv"), ("Excel", "*.xlsx")],
            defaultextension=".csv",
            initialfile="file_pulito.csv"
        )
        if path:
            self.output_var.set(path)

    def _run(self):
        # Prende i valori inseriti dall'utente nei campi di testo
        input_path = self.input_var.get().strip()
        output_path = self.output_var.get().strip()
        # Mostra un errore se non è stto selezionato un file
        if not input_path:
            messagebox.showerror("Errore", "Seleziona un file di input.")
            return
        
        # Se non è stata scelta una destinazione, usa il percorso automatico
        if not output_path:
            output_path = build_output_path(input_path)

        # Carica il file e lo pulisce con le opzioni scelte dall'utente 
        df = load_file(input_path)
        df_pulito = clean(
            df,
            remove_dupes=self.opt_dedup.get(),
            empty_rows=self.opt_empty_rows.get(),
            empty_cols=self.opt_empty_cols.get(),
            strip=self.opt_strip.get(),
            headers=self.opt_headers.get(),

            # Se fill_var è "none" passa None, altrimenti passa la strategia scelta
            missing_strategy=None if self.fill_var.get() == "none" else self.fill_var.get(),
            mysql_mode=self.opt_mysql.get()
        )
        save_file(df_pulito, output_path)

        # Mostra un messaggio di successo con il percorso del file salvato
        messagebox.showinfo("Fatto!", f"File salvato in: \n{output_path}")
        
# Avvia l'applicazione solo se il file viene eseguito direttamente 
# e non importato da un altro file 
if __name__== "__main__":
    app = App()
    app.mainloop()

