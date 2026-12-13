"""Transparent heuristic data-quality scoring, independent of sentiment."""
from datetime import datetime, timezone
from math import isfinite
from urllib.parse import urlparse

from app.providers.macro import INDICATORS
from app.schemas import ReliabilityBreakdown


def numeric(value):
    return isinstance(value, (int, float)) and isfinite(value)


def age_score(value, days, now):
    try:
        date = datetime.fromisoformat(str(value).replace('Z', '+00:00'))
        if date.tzinfo is None:
            date = date.replace(tzinfo=timezone.utc)
        age = (now - date).total_seconds() / 86400
        return 100 if -1 <= age <= days else 50 if days < age <= 2 * days else 0
    except (ValueError, TypeError):
        return 0


def percentage(checks):
    return 100 * sum(bool(x) for x in checks) / len(checks) if checks else 0


def calculate_reliability(findings, demo_mode, now=None):
    if demo_mode:
        return None
    now = now or datetime.now(timezone.utc)
    coverage, freshness, sources, consistency, execution, notes = [], [], [], [], [], []
    for name, provider in [('Market Data Agent', 'yfinance'), ('News & Sentiment Agent', 'gdelt+rss'), ('Macroeconomic Agent', 'world_bank')]:
        f = next((x for x in findings if x['agent_name'] == name), {})
        d = f.get('raw_data') or {}
        ok = f.get('status') == 'completed' and not d.get('is_demo')
        execution.append(ok)
        if not ok:
            coverage.append(0); freshness.append(0); sources.append(0); consistency.append(0)
            notes.append(f'{name}: unavailable, skipped or non-live data.')
            continue
        if provider == 'yfinance':
            bars = d.get('bars', [])
            ind = d.get('indicators', {})
            fields = ['latest_close', 'cumulative_return_pct', 'sma_20', 'sma_50', 'rsi_14', 'macd', 'macd_signal', 'volatility_20d_annualized_pct']
            c = percentage([numeric(ind.get(k)) for k in fields] + [bool(bars)])
            fresh = age_score(bars[-1].get('date'), 5, now) if bars else 0
            valid = percentage([all(numeric(b.get(k)) for k in ['open','high','low','close','volume']) and b['low'] > 0 and b['low'] <= min(b['open'],b['close']) <= max(b['open'],b['close']) <= b['high'] and b['volume'] >= 0 for b in bars])
            source = 80 if bars and d.get('provider') == provider else 0
        elif provider == 'gdelt+rss':
            articles = d.get('articles', [])
            c = percentage([bool(articles), bool(d.get('overall_sentiment')) and bool(articles)])
            fresh = sum(age_score(a.get('published_at'), 7, now) for a in articles) / max(1,len(articles))
            valid = percentage([bool(a.get('title')) and bool(a.get('publisher')) and urlparse(a.get('url') or '').scheme in ('http','https') and bool(urlparse(a.get('url') or '').netloc) for a in articles])
            source = 70 * valid / 100 if d.get('provider') == provider else 0
        else:
            items = {i['key']: i for i in d.get('indicators', [])}
            present = [items[k] for k in INDICATORS if k in items and numeric(items[k].get('value'))]
            c = 100 * len(present) / len(INDICATORS)
            fresh = sum(100 if str(i.get('observation_date','')).isdigit() and 0 <= now.year-int(i['observation_date']) <= 2 else 50 if str(i.get('observation_date','')).isdigit() and 2 < now.year-int(i['observation_date']) <= 4 else 0 for i in present) / max(1,len(present))
            valid = percentage([i['key'] != 'unemployment_pct' or 0 <= i['value'] <= 100 for i in present])
            source = 100 if present and d.get('provider') == provider else 0
        coverage.append(c); freshness.append(fresh); sources.append(source); consistency.append(valid)
        if c < 100 or fresh < 100 or valid < 100:
            notes.append(f'{name}: incomplete, dated or invalid evidence (see breakdown).')
    c, f, s, v = [sum(x)/3 for x in (coverage,freshness,sources,consistency)]
    a = percentage(execution)
    return ReliabilityBreakdown(overall_score=round(.30*c+.25*f+.25*s+.10*a+.10*v,1), coverage=round(c,1), freshness=round(f,1), source_quality=round(s,1), execution=round(a,1), consistency=round(v,1), missing_data_penalties=notes, explanation='Heuristic data quality, not prediction confidence. Provider weights reflect provenance, not independently verified accuracy. Consistency checks data validity, not agreement of market signals.').model_dump()
