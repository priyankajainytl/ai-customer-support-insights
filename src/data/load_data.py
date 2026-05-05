import pandas as pd

def load_data(filepath):
    df = pd.read_csv(filepath)
    return df

if __name__ == "__main__":
    df = load_data("data/raw/complaints_sample.csv")
    print("Shape:", df.shape)
    print("Columns:", df.columns)
    print(df.head(30))