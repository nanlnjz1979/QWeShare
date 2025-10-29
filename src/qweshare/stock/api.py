import os
from typing import Optional, Dict, Any

import requests
import pandas as pd
import logging

BASE_URL = os.getenv("QWESHARE_API_BASE_URL", "http://localhost:8000/").rstrip("/")


def _get_json(path: str, params: Optional[Dict[str, Any]] = None) -> Any:
    url = f"{BASE_URL}/{path.lstrip('/') }"
    try:
        resp = requests.get(url, params=params or {}, timeout=30)
    except Exception as e:
        logging.error("HTTP request error url=%s params=%s err=%s", url, params, e)
        raise
    try:
        resp.raise_for_status()
    except requests.exceptions.HTTPError as e:
        logging.error("HTTP status error url=%s params=%s status=%s err=%s", url, params, resp.status_code, e)
        raise
    try:
        return resp.json()
    except Exception as e:
        logging.error("JSON decode error url=%s err=%s", url, e)
        raise


# 与 AkShare 命名保持一致

def _normalize_symbol(symbol: str) -> str:
    s = (symbol or "").strip()
    # 去掉大小写不敏感的交易所前缀：sh/SZ/sz/SH/bj/BJ
    if len(s) >= 3 and s[:2].lower() in {"sz", "sh", "bj"}:
        return s[2:]
    return s


def stock_zh_a_daily(symbol: str, start_date: Optional[str] = None, end_date: Optional[str] = None,
                      adjust: str = "") -> pd.DataFrame:
    """
    A股日线数据（AkShare: stock_zh_a_daily）
    参数与 AkShare 类似：symbol, start_date, end_date, adjust
    """
    columns=['date', 'open', 'high', 'low', 'close', 'volume', 'amount', 'outstanding_share', 'turnover']
    data = _get_json("api/stocks/data/daily", {
        "symbol": _normalize_symbol(symbol),
        "start_date": start_date,
        "end_date": end_date,
        "adjust": adjust,
    })
    return pd.DataFrame(data, columns=columns)


def stock_info_sh_name_code() -> pd.DataFrame:
    """上证基础数据（AkShare 风格：SSE）"""
    columns=['证券代码', '证券简称', '公司全称', '上市日期']
    data = _get_json("api/stocks/data/basic/sh")
    return pd.DataFrame(data, columns=columns)


def stock_info_sz_name_code() -> pd.DataFrame:
    """深证基础数据（AkShare 风格：SZSE）"""
    columns=['证券代码', '证券简称', '公司全称', '上市日期']
    data = _get_json("api/stocks/data/basic/sz")
    return pd.DataFrame(data, columns=columns)


def stock_info_bj_name_code() -> pd.DataFrame:
    """北京基础数据（AkShare 风格：BJ）"""
    columns=['证券代码', '证券简称', '公司全称', '上市日期']
    data = _get_json("api/stocks/data/basic/bj")
    return pd.DataFrame(data, columns=columns)
