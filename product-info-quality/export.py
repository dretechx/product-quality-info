import pandas as pd
from database import engine


def main():
    df = pd.read_sql_table("products", con=engine)
    df.to_csv("products.csv", index=False)


    print("CSV exported successfully to products.csv")


if __name__ == "__main__":
    main()