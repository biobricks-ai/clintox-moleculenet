import pandas as pd
import json
import os
import sys

def check_file_exists(path):
    if not os.path.exists(path):
        print(f"Error: File {path} not found")
        sys.exit(1)

def validate_brick():
    print("Running validation...")
    
    # Check files
    check_file_exists("brick/clintox.parquet")
    check_file_exists(".bb/brick.jsonld")
    check_file_exists(".bb/provenance.jsonld")
    check_file_exists(".bb/datapackage.json")
    
    # Load data
    df = pd.read_parquet("brick/clintox.parquet")
    print(f"Data loaded. Shape: {df.shape}")
    
    # Load datapackage
    with open(".bb/datapackage.json") as f:
        datapackage = json.load(f)
    
    schema_cols = [c['name'] for c in datapackage['tables'][0]['tableSchema']['columns']]
    
    # Check columns
    df_cols = df.columns.tolist()
    if set(df_cols) != set(schema_cols):
        print(f"Error: Column mismatch. Expected {schema_cols}, got {df_cols}")
        sys.exit(1)
        
    print("Columns match schema.")
    
    # Check for empty values
    if df.isnull().any().any():
        print("Warning: Null values found.")
        print(df.isnull().sum())
    
    print("Validation passed.")

if __name__ == "__main__":
    validate_brick()
