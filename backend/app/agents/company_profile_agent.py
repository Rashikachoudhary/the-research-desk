"""Deterministic normalization of untrusted company metadata."""
from collections.abc import Mapping
from datetime import datetime, timezone
from app.agents.schemas import AgentFinding
from app.schemas import AgentStatus, CompanyProfile, DataFreshness
from app.providers.company_profile import fetch_company_profile

NAME = "Company Profile Agent"
FIELDS = {"sector": "sector", "industry": "industry", "business_description": "longBusinessSummary"}


def run_company_profile_agent(symbol, demo_mode=False, enabled=True):
    profile = CompanyProfile(ticker=symbol)
    status = AgentStatus.UNAVAILABLE
    error = None
    if not enabled or demo_mode:
        status = AgentStatus.SKIPPED
        profile.status = "skipped"
        profile.issues = ["Disabled by configuration." if not enabled else "No real company profile in demo mode."]
    else:
        try:
            raw = fetch_company_profile(symbol)
            if not isinstance(raw, Mapping):
                raise ValueError("Invalid provider payload")
            if raw.get("symbol") is not None and (not isinstance(raw["symbol"], str) or raw["symbol"].strip().upper() != symbol.upper()):
                raise ValueError("Provider symbol mismatch")
            profile.source = "Yahoo Finance"
            profile.retrieved_at = datetime.now(timezone.utc)
            for field, key in FIELDS.items():
                value = raw.get(key)
                if isinstance(value, str) and value.strip() and value.strip().casefold() not in {"n/a", "none", "null", "unknown", "-"}:
                    setattr(profile, field, " ".join(value.split()))
                else:
                    profile.issues.append(f"{field}: {'malformed' if value is not None and not isinstance(value, str) else 'missing'}")
            count = sum(getattr(profile, field) is not None for field in FIELDS)
            profile.status = "complete" if count == 3 else "partial" if count else "unavailable"
            status = AgentStatus.COMPLETED if count else AgentStatus.UNAVAILABLE
        except Exception:
            profile.status = "failed"
            profile.issues = ["Company profile provider failed or returned invalid metadata."]
            status = AgentStatus.FAILED
            error = "Company profile could not be retrieved."
    finding = AgentFinding(agent_name=NAME, status=status, error=error,
        retrieved_at=profile.retrieved_at, data_freshness=DataFreshness.UNAVAILABLE,
        key_findings=[f"Company profile: {profile.status}."], missing_information=profile.issues,
        confidence_explanation="Provider-reported context; observation date and accuracy are not independently verified.",
        data_sources=[profile.source] if profile.source else [], raw_data={"company_profile": profile.model_dump(mode="json")})
    return finding, profile
