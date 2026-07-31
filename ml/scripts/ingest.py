import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql://admin:admin123@localhost:5432/readmission_db")

# file_path_diabetic_data = "../../data/raw/diabetic_data.csv"
file_path_ids_mapping = "../../data/raw/IDS_mapping.csv"

df_diabetic_data = pd.read_csv(file_path_diabetic_data, na_values=["?"])

print(f"Nombre de lignes diabetic_data: {len(df_diabetic_data)}")
print(f"Nombre de colonnes diabetic_data: {len(df_diabetic_data.columns)}")

df_diabetic_data.to_sql(
    "raw_diabetic_data",
    engine,
    if_exists="replace",
    index=False
)

# -----------------------

# Correspondance fichier → nom de table
files_to_tables = {
    "../../data/raw/IDS_admission_type.csv": "admission_type",
    "../../data/raw/IDS_admission_source.csv": "admission_source",
    "../../data/raw/IDS_discharge_disposition.csv": "discharge_disposition",
}

for filepath, table_name in files_to_tables.items():
    df = pd.read_csv(filepath)
    
    # Nettoyage : enlève les espaces en trop dans les descriptions
    df["description"] = df["description"].astype(str).str.strip()
    
    print(f"--- {table_name} ---")
    print(df.head())
    print(f"{len(df)} lignes\n")
    
    df.to_sql(table_name, engine, if_exists="replace", index=False)

print("Chargement terminé !")



