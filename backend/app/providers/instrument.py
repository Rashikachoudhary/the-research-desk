"""Validate ticker identity and exchange using Yahoo Finance metadata."""

import logging
from typing import Any

import yfinance as yf

from app.schemas import Exchange, normalize_ticker

logger = logging.getLogger(__name__)

VALIDATED = "VALIDATED"
INVALID = "INVALID"
UNVERIFIED = "UNVERIFIED"

EXCHANGE_IDENTIFIERS = {
    Exchange.NSE: {"NSI", "NSE", "NSEI"},
    Exchange.NASDAQ: {
        "NMS", "NGM", "NCM", "NASDAQ",
        "NASDAQGS", "NASDAQGM", "NASDAQCM",
    },
    Exchange.NYSE: {"NYQ", "NYSE"},
}


def _get_metadata(symbol: str) -> dict[str, Any]:
    ticker = yf.Ticker(symbol)

    info = {}

    # Primary metadata retrieval
    try:
        info = ticker.get_info() or {}

        if info.get("quoteType") and _identify_exchange(info):
            return info

    except Exception as exc:
        logger.warning(
            "Primary metadata retrieval failed for %s: %s",
            symbol,
            exc,
        )

    # Alternative metadata retrieval
    try:
        history = ticker.history(period="5d")

        if history.empty:
            return info

        metadata = ticker.history_metadata or {}

        if str(metadata.get("symbol") or "").upper() != symbol.upper():
            return info

        fallback = {
            "symbol": metadata.get("symbol"),
            "quoteType": metadata.get("instrumentType"),
            "exchange": metadata.get("exchangeName"),
            "fullExchangeName": metadata.get("fullExchangeName"),
            "currency": metadata.get("currency"),
            "longName": metadata.get("longName"),
            "shortName": metadata.get("shortName"),
        }

        # Do not accept conflicting instrument types
        if (
            info.get("quoteType")
            and fallback.get("quoteType")
            and str(info["quoteType"]).upper()
            != str(fallback["quoteType"]).upper()
        ):
            return {}

        primary_exchange = _identify_exchange(info)
        fallback_exchange = _identify_exchange(fallback)

        if (
            primary_exchange
            and fallback_exchange
            and primary_exchange != fallback_exchange
        ):
            return {}

        if fallback.get("quoteType") and fallback_exchange:
            logger.info(
                "Historical metadata fallback successful for %s",
                symbol,
            )

            return fallback

    except Exception as exc:
        logger.warning(
            "Historical metadata retrieval failed for %s: %s",
            symbol,
            exc,
        )

    return info


def _identify_exchange(info: dict[str, Any]) -> Exchange | None:
    code = str(info.get("exchange") or "").upper()
    full_name = str(info.get("fullExchangeName") or "").upper()

    for exchange, identifiers in EXCHANGE_IDENTIFIERS.items():
        if code in identifiers or full_name in identifiers:
            return exchange

    if "NASDAQ" in full_name:
        return Exchange.NASDAQ

    if "NEW YORK STOCK EXCHANGE" in full_name:
        return Exchange.NYSE

    if full_name == "NSE":
        return Exchange.NSE

    return None


def _alternate_symbol(ticker: str, exchange: Exchange) -> str | None:
    cleaned = ticker.strip().upper()

    if exchange == Exchange.NSE:
        return cleaned.removesuffix(".NS")

    if not cleaned.endswith(".NS"):
        return f"{cleaned}.NS"

    return None


def validate_instrument(ticker: str, exchange: Exchange) -> dict[str, str]:
    """Verify equity type and exchange. Missing metadata is UNVERIFIED."""

    normalized = normalize_ticker(ticker, exchange)

    try:
        info = _get_metadata(normalized)

    except Exception as exc:
        return {
            "status": UNVERIFIED,
            "message": f"Market-data provider could not verify listing: {exc}",
        }

    quote_type = str(info.get("quoteType") or "").upper()
    actual_exchange = _identify_exchange(info)

    if quote_type and quote_type != "EQUITY":
        return {
            "status": INVALID,
            "message": (
                f"{normalized} is not an equity instrument "
                f"(provider type: {quote_type})."
            ),
        }

    if quote_type == "EQUITY" and actual_exchange == exchange:
        return {
            "status": VALIDATED,
            "message": (
                f"{normalized} verified as an equity listed on "
                f"{exchange.value}."
            ),
        }

    alternate = _alternate_symbol(ticker, exchange)

    if alternate and not quote_type:
        try:
            alternate_info = _get_metadata(alternate)

            alternate_type = str(
                alternate_info.get("quoteType") or ""
            ).upper()

            alternate_exchange = _identify_exchange(alternate_info)

            if alternate_type == "EQUITY" and alternate_exchange:
                return {
                    "status": INVALID,
                    "message": (
                        f"{ticker.upper()} appears to be listed on "
                        f"{alternate_exchange.value}, not {exchange.value}. "
                        "Check the selected exchange."
                    ),
                }

        except Exception:
            pass

    if quote_type == "EQUITY" and actual_exchange:
        return {
            "status": INVALID,
            "message": (
                f"{normalized} is listed on {actual_exchange.value}, "
                f"not the selected exchange {exchange.value}."
            ),
        }

    return {
        "status": UNVERIFIED,
        "message": (
            f"Could not verify {normalized} as an equity listed on "
            f"{exchange.value}. Market-data provider returned "
            "insufficient metadata. Please try again later."
        ),
    }