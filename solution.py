import pandas
import re

def add_virtual_column(df: pandas.DataFrame, role: str, new_column: str) -> pandas.DataFrame:

    if not re.fullmatch(r"[a-zA-Z_]+", new_column):
        return pandas.DataFrame([])
    

    if "+" in role:
        cols = role.split("+")
        col1 = cols[0].strip()
        col2 = cols[1].strip()
        if col1 not in df.columns or col2 not in df.columns:
            return pandas.DataFrame([])
        df[new_column] = df[col1] + df[col2]

    elif "-" in role:
        cols = role.split("-")
        col1 = cols[0].strip()
        col2 = cols[1].strip()
        if col1 not in df.columns or col2 not in df.columns:
            return pandas.DataFrame([])
        df[new_column] = df[col1] - df[col2]

    elif "*" in role:
        cols = role.split("*")
        col1 = cols[0].strip()
        col2 = cols[1].strip()
        if col1 not in df.columns or col2 not in df.columns:
            return pandas.DataFrame([])
        df[new_column] = df[col1] * df[col2]

    else:
        return pandas.DataFrame([])
    
    return df






