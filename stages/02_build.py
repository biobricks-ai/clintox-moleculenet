import pandas as pd
import os

input_path = "download/clintox.csv.gz"
output_path = "brick/clintox.parquet"

print(f"Reading {input_path}...")
df = pd.read_csv(input_path)

print("Data columns:", df.columns)
print(f"Shape: {df.shape}")

# Ensure SMILES column exists and rename if necessary (usually it's 'smiles')
# In MoleculeNet Clintox, it's typically 'smiles'.
if 'smiles' in df.columns:
    df.rename(columns={'smiles': 'SMILES'}, inplace=True)
elif 'SMILES' not in df.columns:
    # Try to find a column that looks like SMILES
    for col in df.columns:
        if df[col].astype(str).str.contains('C').any(): # heuristic
             print(f"Warning: Assuming '{col}' is SMILES")
             df.rename(columns={col: 'SMILES'}, inplace=True)
             break

# The dataset contains FDA_APPROVED and CT_TOX_FREE columns
# We keep all columns.

print(f"Writing to {output_path}...")
os.makedirs("brick", exist_ok=True)
df.to_parquet(output_path, index=False)

print("Build complete.")
