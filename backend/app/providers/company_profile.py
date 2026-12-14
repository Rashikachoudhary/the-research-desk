"""Retrieve only company metadata; never infer business fields."""
import yfinance as yf


def fetch_company_profile(symbol: str):
    return yf.Ticker(symbol).get_info()
