import pandas as pd
try:
    import qweshare.core.api as ak
except ImportError:
    try:
        import qweshare as ak
    except ImportError:
        try:
            import akshare as ak
        except ImportError as e:
            raise ImportError("无法导入 qweshare.core.api、qweshare 或 akshare，请安装其中之一") from e

def test_stock_zh_a_daily():
    
    df = ak.stock_zh_a_daily("bj920992", start_date="20240101", end_date="20250103", adjust="")
    print(df)
    assert isinstance(df, pd.DataFrame)
    assert not df.empty
    

if __name__ == "__main__":
    test_stock_zh_a_daily()
