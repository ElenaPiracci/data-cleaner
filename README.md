# Data Cleaner

Scalable framework for cleaning structured files (CSV, Excel, ...).
Available with both graphical and command line interfaces.

## Features

- Removing duplicate rows
- Deleting empty rows and columns
- Columns name normalization
- Missing value management (mean, median, zero)
- Database mode: Remove accents, special characters, and newlines for direct import into DB structure

## Settings

Make sure you have Python 3.10 or higher, then install the dependencies:

```powershell
pip install -r requirements.txt
```

## Download

### If you don't use Git:
1. Click the "Code" button at the top right
2. Click "Download ZIP"
3. Unzip the downloaded file

## Usage

### Database mode

> In this version only MySQL has been mapped

Enable this mode if you want to import clean files into DB.
Automatically removes accents, apostrophes, quotation marks, and newlines.

**GUI**: tick "MySQL mode" 
**CLI**: add `--mysql-mode` at command line

### GUI

```powershell
python3 gui/app.py
```


### CLI

```powershell
python3 cli/clean.py --file yourfile.csv
```

