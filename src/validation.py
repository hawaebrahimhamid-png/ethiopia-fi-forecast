def check_empty(df, name):

    if df.empty:

        print(f"{name} data not found.")

        return False

    print(f"{name} loaded successfully.")

    return True
