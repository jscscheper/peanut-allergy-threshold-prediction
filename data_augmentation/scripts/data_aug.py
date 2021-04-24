import pandas as pd

# Read in files
both_types = pd.read_csv("/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/both_types.csv")
pos_only = pd.read_csv("/commons/docent/Thema11/VliegBoerstra/DennisMartijn/csv_final_datasets/positives_only.csv")

# Pretty print first instance
print(both_types.iloc[0])
print(pos_only.iloc[0])


