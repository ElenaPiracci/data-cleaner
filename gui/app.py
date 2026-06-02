"""

gui/app.py

Tkinter GUI for the data cleaner.

"""

import sys
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

sys.path.insert(0, ".")

from core.file_io import load_file, save_file, build_output_path
from core.cleaner import clean


class App(tk.Tk):

    def __init__(self):

        super().__init__()
        self.title("Data Cleaner")
        self.resizable(False, False)
        self.build_ui()

    def build_ui(self):

        pad = {"padx": 12, "pady": 6}

        # =============== FILE ===============

        file_frame = ttk.LabelFrame(self, text="File", padding=8)
        file_frame.grid(row=0, column=0, columnspan=2, sticky="ew", **pad)

        # Input file
        self.input_var = tk.StringVar()
        ttk.Entry(file_frame, textvariable=self.input_var, width=50).grid(row=0, column=0, padx=(0, 6))
        ttk.Button(file_frame, text="Choose file...", command=self._browse_input).grid(row=0, column=1)

        # Output file
        ttk.Label(file_frame, text="Save as:").grid(row=1, column=0, sticky="w", pady=(6, 0))
        self.output_var = tk.StringVar()
        ttk.Entry(file_frame, textvariable=self.output_var, width=50).grid(row=2, column=0, padx=(0, 6))
        ttk.Button(file_frame, text="Choose destination...", command=self._browse_output).grid(row=2, column=1)

        # =============== OPTIONS ===============

        opts_frame = ttk.LabelFrame(self, text="Options", padding=8)
        opts_frame.grid(row=1, column=0, sticky="nsew", **pad)

        # Cleaning toggles (all on by default, except MySQL mode)
        self.opt_dedup = tk.BooleanVar(value=True)
        self.opt_empty_rows = tk.BooleanVar(value=True)
        self.opt_empty_cols = tk.BooleanVar(value=True)
        self.opt_strip = tk.BooleanVar(value=True)
        self.opt_headers = tk.BooleanVar(value=True)
        self.opt_mysql = tk.BooleanVar(value=False)

        ttk.Checkbutton(opts_frame, text="Remove duplicates", variable=self.opt_dedup).grid(row=0, column=0, sticky="w")
        ttk.Checkbutton(opts_frame, text="Remove empty rows", variable=self.opt_empty_rows).grid(row=1, column=0, sticky="w")
        ttk.Checkbutton(opts_frame, text="Remove empty columns", variable=self.opt_empty_cols).grid(row=2, column=0, sticky="w")
        ttk.Checkbutton(opts_frame, text="Trim extra whitespace", variable=self.opt_strip).grid(row=3, column=0, sticky="w")
        ttk.Checkbutton(opts_frame, text="Normalize columns", variable=self.opt_headers).grid(row=4, column=0, sticky="w")
        ttk.Checkbutton(opts_frame, text="MySQL mode", variable=self.opt_mysql).grid(row=5, column=0, sticky="w")

        # =============== MISSING VALUES ===============

        missing_frame = ttk.LabelFrame(self, text="Missing Values", padding=8)
        missing_frame.grid(row=1, column=1, sticky="nsew", **pad)

        # Strategy for filling empty numeric cells
        self.fill_var = tk.StringVar(value="none")
        ttk.Radiobutton(missing_frame, text="Do nothing", variable=self.fill_var, value="none").grid(row=0, column=0, sticky="w")
        ttk.Radiobutton(missing_frame, text="Fill empty values with the mean", variable=self.fill_var, value="mean").grid(row=1, column=0, sticky="w")
        ttk.Radiobutton(missing_frame, text="Fill empty values with the median", variable=self.fill_var, value="median").grid(row=2, column=0, sticky="w")
        ttk.Radiobutton(missing_frame, text="Fill empty values with ZERO", variable=self.fill_var, value="zero").grid(row=3, column=0, sticky="w")

        # =============== RUN ===============

        ttk.Button(self, text="Clean file", command=self._run).grid(row=2, column=0, columnspan=2, pady=10)

    # =============== CALLBACKS ===============

    def _browse_input(self):

        path = filedialog.askopenfilename(
            title="Choose the file",
            filetypes=[("Supported files", "*.csv *.xlsx *.xls")]
        )
        if path:
            self.input_var.set(path)

    def _browse_output(self):

        path = filedialog.asksaveasfilename(
            title="Save cleaned file",
            filetypes=[("CSV", "*.csv"), ("Excel", "*.xlsx")],
            defaultextension=".csv"
        )
        if path:
            self.output_var.set(path)

    def _run(self):

        input_path = self.input_var.get().strip()
        output_path = self.output_var.get().strip()

        # input is required, output can be derived from it
        if not input_path:
            messagebox.showerror("Error", "Please select an input file.")
            return
        if not output_path:
            output_path = build_output_path(input_path)

        df = load_file(input_path)
        df_clean = clean(
            df,
            remove_dupes=self.opt_dedup.get(),
            empty_rows=self.opt_empty_rows.get(),
            empty_cols=self.opt_empty_cols.get(),
            strip=self.opt_strip.get(),
            headers=self.opt_headers.get(),
            missing_strategy=None if self.fill_var.get() == "none" else self.fill_var.get(),
            mysql_mode=self.opt_mysql.get()
        )
        save_file(df_clean, output_path)
        messagebox.showinfo("Done!", f"File saved in: \n{output_path}")


if __name__ == "__main__":
    app = App()
    app.mainloop()
