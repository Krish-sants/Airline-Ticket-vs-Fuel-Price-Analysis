import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def load_data(path):
    return pd.read_csv(path)

def preprocess(df):
    df.drop_duplicates(inplace=True)
    df.fillna(method='ffill', inplace=True)
    return df

def plot_trends(df, date_col, price_col, fuel_col):
    plt.figure(figsize=(12,6))
    plt.plot(df[date_col], df[price_col], label='Ticket Price')
    plt.plot(df[date_col], df[fuel_col], label='Fuel Price')
    plt.legend()
    plt.title("Ticket Price vs Fuel Cost Over Time")
    plt.show()

def correlation_analysis(df, col1, col2):
    corr = df[col1].corr(df[col2])
    print(f"Correlation: {corr}")
    return corr

if __name__ == "__main__":
    df = load_data("data/dataset.csv")
    df = preprocess(df)
    correlation_analysis(df, "ticket_price", "fuel_price")