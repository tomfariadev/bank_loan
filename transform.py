import pandas as pd

def transform_data(df: pd.DataFrame)-> pd.DataFrame:
    df = get_age_range(df)
    df = convert_CCAvg(df)
    df = create_features(df)
    return df

def get_age_range(df: pd.DataFrame) -> pd.DataFrame:
    bins_age_range = [0, 20, 25, 30, 40, 50, 60, 70, 100]
    labels_age_range = [
        '18-20',
        '21-25',
        '26-30',
        '31-40',
        '41-50',
        '51-60',
        '61-70',
        '70+'
    ]

    df["age_range"] = pd.cut(
        df["Age"],
        bins=bins_age_range,
        labels=labels_age_range,
        right=True
    )    
    return df

def convert_CCAvg(df: pd.DataFrame) -> pd.DataFrame:
    df['CCAvg'] = df['CCAvg'].astype(str)
    df['CCAvg'] = df['CCAvg'].str.replace('/', '.', regex=False)
    df['CCAvg'] = pd.to_numeric(df['CCAvg'], errors='coerce')
    df['CCAvg_Annual'] = df['CCAvg'] * 12

    return df

def create_features(df: pd.DataFrame) -> pd.DataFrame:
    df["Income_Monthly"] = df["Income"] / 12

    # Cliente pegou empréstimo?
    df["Has_Loan"] = df["Personal Loan"].apply(lambda x: "Sim" if x == 1 else "Não")

    # Perfil de renda, Quem pega mais empréstimo?
    df["Income_Level"] = pd.cut(
        df["Income_Monthly"],
        bins=[0, 3000, 7000, 15000, 30000, 100000],
        labels=["Baixa", "Média", "Alta", "Muito Alta", "Elite"]
    )

    # Score simples de propensão modelo heurístico, Quem tem maior propensão?
    df["Score_Credito"] = (
        df["Income_Monthly"] * 0.4 +
        df["CCAvg"] * 0.3 +
        df["Experience"] * 0.3
    )

    return df