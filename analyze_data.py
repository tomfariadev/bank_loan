import pandas as pd
import seaborn as sns
import matplotlib
import matplotlib.pyplot as plt

def analyze_df(df: pd.DataFrame) -> pd.DataFrame:
    get_corr(df)    
    return df

def get_corr(df: pd.DataFrame):
    df_corr = df.corr(numeric_only=True)
    #print(df_corr['Personal Loan'].sort_values(ascending=False))    
    # Idade e experiência possuem correlação quase perfeita. Age vs Experience = 0.99
    # Existe forte relação entre renda e contratação de empréstimo.Income vs Personal Loan = 0.50
    # Clientes que utilizam produtos financeiros (CD ou investimentos) têm maior probabilidade de contratar crédito. campanhas de cross-sell
    return df