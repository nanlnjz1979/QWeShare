import pandas as pd
import qweshare.stock.api as ak


def test_stock_zh_a_daily():
    
    df = ak.stock_zh_a_daily("920992", start_date="20240101", end_date="20250103", adjust="")
    print(df)
    assert isinstance(df, pd.DataFrame)
    assert not df.empty
    

if __name__ == "__main__":
    test_stock_zh_a_daily()
