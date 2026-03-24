from extract_data import load_csv
from eda import eda
from transform import transform_data
from analyze_data import analyze_df

def run_main():
    df_raw = load_csv("./data/Bank_Personal_Loan_Modelling.csv", ",")
    df_transformed = transform_data(df_raw)
    df_analyzed = analyze_df(df_transformed)
    print(eda(df_analyzed))

    
if __name__ == "__main__":
    run_main()