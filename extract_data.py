import pandas as pd 

def load_csv(file: str, sep: str)-> pd.DataFrame:    
    try:
        print(f"Loading {file}")
        df = pd.read_csv(file, sep=sep)
    except Exception as e:
        print(f"Erro ao abrir o arquivo!\n{e}")
    else:
        print("File loaded!")

    return df