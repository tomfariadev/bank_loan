import pandas as pd

def eda(df: pd.DataFrame) -> pd.DataFrame:
    # Exploratory Data Analysis
    # understand the structure and content of the data before diving deeper into analysis.
    variables = []
    dtypes = []
    count = []
    unique = []
    missing = []
    missing_perc = []

    for item in df.columns:
        variables.append(item)
        dtypes.append(df[item].dtype)
        count.append(len(df[item]))
        unique.append(len(df[item].unique()))
        missing.append(df[item].isna().sum())
        missing_perc.append(df[item].isna().sum() * 100 / len(df))

    df_output = pd.DataFrame({
        "Variables": variables,
        "Dtypes": dtypes,
        "Number entries": count,
        "Uniques": unique,
        "Missing value": missing,
        "Missing value percentage": missing_perc,
    })

    try:
        df_output.to_csv("./data/eda.csv")
    except Exception as e:
        print(f"Erro ao criar arquivo: {e}")
    else:
        print("File created!")
    return df_output