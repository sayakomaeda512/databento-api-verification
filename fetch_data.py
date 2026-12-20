import os
import sys
import databento as db


def main():
    dataset = os.getenv("DB_DATASET", "XNAS.ITCH")
    symbol = os.getenv("DB_SYMBOL", "AAPL")
    schema = os.getenv("DB_SCHEMA", "ohlcv-1d")
    start_date = os.getenv("DB_START_DATE", "2024-01-02")
    end_date = os.getenv("DB_END_DATE", "2024-01-05")

    print(f"Fetching {symbol} from {dataset} ({start_date} to {end_date})...")

    try:
        client = db.Historical()
        data = client.timeseries.get_range(
            dataset=dataset,
            symbols=[symbol],
            schema=schema,
            start=start_date,
            end=end_date,
        )
        df = data.to_df()
        print(" Data retrieved successfully:\n")
        print(df)

    except Exception as e:
        print(f" API Request Failed: {e}", file=sys.stderr)
        sys.exit(1)



if __name__ == "__main__":
    main()

