# Company profile integration
Base: supplied Phase 3 archive, not the current deployed checkout. Merge changes rather than overwriting local deployment fixes.

## Data flow and contracts
Existing instrument gate → init → four independent branches → aggregate → synthesis → existing POST/SSE result. Profile branch owns `profile_finding` and `company_profile`; no reducer is needed because each key has one writer per run. Existing financial reliability receives only market/news/macro findings. Synthesis receives optional descriptive context, not a fourth financial signal. Existing response keys remain; `company_profile` is additive and agent list now has five entries. SSE progress shape is unchanged. No WebSocket endpoint exists; SSE is the actual transport and is tested instead.

Provider `get_info()` returns sector, industry, longBusinessSummary. Normalize whitespace, preserve original wording, map missing/invalid fields to null with issues. No LLM generates profile fields. Wrong symbol or malformed payload fails with a generic error. Missing fields yield partial/unavailable. Demo and disabled mode skip without network. Retrieval timestamp is not an observation date. Partial profile counts as completed execution, not complete data. No shared mutable profile state. A separate metadata request may increase latency/provider load. No taxonomy mapping beyond whitespace normalization. Existing synthesis may still hallucinate; prompt constraints are not a guarantee.

Example (illustrative): `{"ticker":"AAPL","status":"partial","sector":"Technology","industry":null,"business_description":null,"source":"Yahoo Finance","issues":["industry: missing","business_description: missing"]}`.

Trace: profile running → completed (partial or complete), unavailable, failed, or skipped → synthesis running → terminal synthesis → result. Parallel event ordering is nondeterministic. Blocked instruments emit skipped for all five. UI distinguishes profile data status from agent execution status.

## Verification
From backend: `python -m pip install -r requirements.txt`, `python -m pytest -q`. Expected: all tests pass; not verified here because dependencies cannot be downloaded. From frontend: `npm ci`, `npm run build`, `npm run dev`. Set root `.env` ENABLE_COMPANY_PROFILE_AGENT=true, DEMO_MODE=false for live testing. Run AAPL/NASDAQ and RELIANCE/NSE, inspect profile and existing charts/memo/reliability; try invalid ticker; disable flag and confirm skipped profile. Demo mode shows no real profile. Existing Gemini configuration unchanged. No production deployment performed.
