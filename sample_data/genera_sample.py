import pandas as pd

data = {
    "First Name ": ["Alicè", "Bòb", "  Charlié", "Alicè", None],
    "Last Name": ["Smith", "Jonès", "Brøwn", "Smith", None],
    "Age": [28, 34, None, 28, None],
    "Empty Col": [None, None, None, None, None],
}

df = pd.DataFrame(data)
df.to_csv("sample_data/sample_dirty.csv", index=False)
print("File creato!")
