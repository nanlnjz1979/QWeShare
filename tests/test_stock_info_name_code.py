import pandas as pd
import time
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
            
from concurrent.futures import ThreadPoolExecutor, as_completed


def test_stock_info_sh_name_code():
    df = ak.stock_info_sh_name_code()
    #print(df[['证券代码', '证券简称', '公司全称', '上市日期']])
    assert isinstance(df, pd.DataFrame)
    assert not df.empty

    return df


def test_stock_info_sz_name_code():
    df = ak.stock_info_sz_name_code()
    #print(df)
    assert isinstance(df, pd.DataFrame)
    assert not df.empty

    return df


def test_stock_info_bj_name_code():
    df = ak.stock_info_bj_name_code()
    #print(df)
    assert isinstance(df, pd.DataFrame)
    assert not df.empty

    return df
if __name__ == "__main__":

    test_stock_info_sh_name_code()
    test_stock_info_sz_name_code()
    test_stock_info_bj_name_code()
    
    funcs = [test_stock_info_sh_name_code, test_stock_info_sz_name_code, test_stock_info_bj_name_code] * 7  # 21次，接近20线程
    print("开始测试...")
    def run_with_time(func):
        start = time.time()
        func()
        print(f"{func.__name__} 耗时: {time.time() - start:.2f}s")

    with ThreadPoolExecutor(max_workers=20) as pool:
        futures = [pool.submit(run_with_time, f) for f in funcs]
        for f in as_completed(futures):
            pass
    print("测试完成")
