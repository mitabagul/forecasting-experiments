import pandas as pd


def load_series(path: str) -> pd.DataFrame:
    """
    Load a time series dataset with columns: date, demand.
    """
    df = pd.read_csv(path, parse_dates=["date"])
    df = df.sort_values("date").reset_index(drop=True)
    return df


def naive_forecast(df: pd.DataFrame, horizon: int = 1) -> list:
    """
    Naive forecast: future values equal the last observed value.
    """
    last_value = df["demand"].iloc[-1]
    return [last_value] * horizon


def moving_average_forecast(df: pd.DataFrame, window: int = 3, horizon: int = 1) -> list:
    """
    Moving average forecast using the last `window` observations.
    """
    avg = df["demand"].tail(window).mean()
    return [round(avg, 2)] * horizon


if __name__ == "__main__":
    df = load_series("data/demand.csv")

    naive = naive_forecast(df, horizon=3)
    ma = moving_average_forecast(df, window=3, horizon=3)

    print("Naive forecast (next 3):", naive)
    print("Moving average forecast (next 3):", ma)
