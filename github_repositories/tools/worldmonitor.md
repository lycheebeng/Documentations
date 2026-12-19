# koala73/worldmonitor

[https://github.com/koala73/worldmonitor](https://github.com/koala73/worldmonitor) · list: [Tools](README.md) · captured 2026-12-19

## What it is for

A real-time global intelligence dashboard with a REST API and an MCP server (AGPL-3.0). It tracks geopolitics, armed conflict and unrest, shipping chokepoints and vessel traffic, military flights, markets and prediction markets, tariffs and sanctions, natural hazards, cyber threats, internet outages and country risk on one map. A Claude plugin gives six summary skills, and 30 API skills each wrap one data feed. Eight more skills only help maintain the repo.

**Use it when:** You want an agent to answer "what is happening in the world / in this country / at this chokepoint right now" with sourced, live data.

## How it works

```mermaid
flowchart LR
  F["Feeds: news, UCDP, USGS,<br/>AIS, ADS-B, markets, OFAC"] --> S["Seeders → Redis"]
  S --> API["WorldMonitor API / RPC"]
  API --> D["Map dashboard"]
  API --> MCP["MCP server"]
  MCP --> AG["Agent + skills:<br/>world brief, country risk, markets"]
```

## Skills (44)

| Skill | What it does / when to use |
|---|---|
| [`add-data-source`](https://github.com/koala73/worldmonitor/blob/HEAD/.agents/skills/add-data-source/SKILL.md) | Add a new WorldMonitor data source or map layer end to end — Railway seeder, Redis seed-meta and health registration, RPC, service, layer toggle, source attribution, and docs. |
| [`add-rpc-endpoint`](https://github.com/koala73/worldmonitor/blob/HEAD/.agents/skills/add-rpc-endpoint/SKILL.md) | Add a WorldMonitor JSON API endpoint as a sebuf RPC — proto definition, make generate, handler, gateway, client wrapper, and contract checks. |
| [`add-rss-feed`](https://github.com/koala73/worldmonitor/blob/HEAD/.agents/skills/add-rss-feed/SKILL.md) | Add or change a WorldMonitor news/RSS feed — catalog entry, RSS proxy allowlist mirrors, source tier, propaganda-risk review, and attribution. |
| [`review-worldmonitor-change`](https://github.com/koala73/worldmonitor/blob/HEAD/.agents/skills/review-worldmonitor-change/SKILL.md) | Review a WorldMonitor diff or PR with the repo's review lenses (TypeScript quality, security, performance, architecture, simplicity) and its key code patterns. |
| [`sentry-triage`](https://github.com/koala73/worldmonitor/blob/HEAD/.agents/skills/sentry-triage/SKILL.md) | Triage WorldMonitor Sentry issues — classify unresolved events as noise, already-fixed, product bugs, or needs-human; optionally ship a tested fix. |
| [`verify-brief-erasure`](https://github.com/koala73/worldmonitor/blob/HEAD/.agents/skills/verify-brief-erasure/SKILL.md) | Model-check that account erasure leaves no brief behind when a digest compose runs at the same time. |
| [`verify-relay-claims`](https://github.com/koala73/worldmonitor/blob/HEAD/.agents/skills/verify-relay-claims/SKILL.md) | Model-check that the notification relay alerts every matched user once when a Redis or Convex request fails. |
| [`verify-worldmonitor`](https://github.com/koala73/worldmonitor/blob/HEAD/.agents/skills/verify-worldmonitor/SKILL.md) | Verify WorldMonitor dashboard behavior with existing browser tests or a scoped manual drive. Use for panels, map layers, settings, search, country briefs, boot, or dashboard screenshots. |
| [`chokepoint-check`](https://github.com/koala73/worldmonitor/blob/HEAD/claude-plugin/skills/chokepoint-check/SKILL.md) | Check shipping disruption at maritime chokepoints such as Hormuz, Suez, Bab el-Mandeb, Malacca and Panama - vessel transits today, week-over-week change, risk level and incidents. |
| [`conflict-pulse`](https://github.com/koala73/worldmonitor/blob/HEAD/claude-plugin/skills/conflict-pulse/SKILL.md) | Report active armed-conflict and unrest events with fatalities, dates and locations, alongside alert-flagged news for the same place. Use when the user asks where fighting is happening. |
| [`country-briefing`](https://github.com/koala73/worldmonitor/blob/HEAD/claude-plugin/skills/country-briefing/SKILL.md) | Build a country risk briefing - instability score and its components, travel advisory, sanctions exposure, an AI-written assessment with citations, and IMF macro indicators. |
| [`hazard-watch`](https://github.com/koala73/worldmonitor/blob/HEAD/claude-plugin/skills/hazard-watch/SKILL.md) | List recent significant earthquakes, active wildfires and other natural hazard events worldwide or near a place, from USGS, NRCan and NASA FIRMS feeds. |
| [`market-snapshot`](https://github.com/koala73/worldmonitor/blob/HEAD/claude-plugin/skills/market-snapshot/SKILL.md) | Give a market snapshot - equity, commodity and crypto movers, sector performance and the Fear and Greed index - with quote times. |
| [`world-brief`](https://github.com/koala73/worldmonitor/blob/HEAD/claude-plugin/skills/world-brief/SKILL.md) | Summarize the main global developments right now from World Monitor's hourly, source-checked world brief. Use when the user asks what is happening in the world today. |
| [`assess-energy-shock`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/assess-energy-shock/SKILL.md) | Model oil or gas supply shock exposure for a country and chokepoint. |
| [`check-airport-delays`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/check-airport-delays/SKILL.md) | Retrieve current airport delay and cancellation alerts worldwide — delay type, severity, average delay minutes… |
| [`check-chokepoint-status`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/check-chokepoint-status/SKILL.md) | Retrieve live disruption status for the 13 monitored maritime chokepoints (Suez, Hormuz, Malacca, Bab el-Mandeb, …). |
| [`check-country-risk`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/check-country-risk/SKILL.md) | Retrieve composite country risk intelligence — Country Instability Index (CII), travel advisory level, and active… |
| [`check-forecast-signals`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/check-forecast-signals/SKILL.md) | Retrieve probabilistic forecasts and their scorecard context. |
| [`check-sanctions-pressure`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/check-sanctions-pressure/SKILL.md) | Retrieve normalized OFAC sanctions pressure — designation summaries, recent additions, and per-country/per-program… |
| [`compare-macro-history`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/compare-macro-history/SKILL.md) | Compare CPI, interest rates and sovereign yield histories from seeded official reports. Use for inflation or rate trends. |
| [`fetch-country-brief`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/fetch-country-brief/SKILL.md) | Open the WorldMonitor country interface in a UI-capable MCP host; use the text assessment endpoint for text-only output. |
| [`fetch-news-digest`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/fetch-news-digest/SKILL.md) | Retrieve the pre-aggregated digest of World Monitor's curated news feeds, bucketed by category, with per-article threat… |
| [`fetch-resilience-score`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/fetch-resilience-score/SKILL.md) | Retrieve the composite country resilience score (0-100) and its domain/pillar breakdown for a single country. |
| [`get-market-quotes`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/get-market-quotes/SKILL.md) | Retrieve real-time equity, index, and ETF quotes with price, change, and sparkline history. |
| [`get-prediction-markets`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/get-prediction-markets/SKILL.md) | Retrieve active prediction-market contracts (Polymarket) with live yes-price probabilities, volume, and close dates. |
| [`lookup-bilateral-tariff`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/lookup-bilateral-tariff/SKILL.md) | Look up the applied tariff on one HS6 product imported by one country from another (MFN, partner-specific preferential…). |
| [`lookup-us-import-duty`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/lookup-us-import-duty/SKILL.md) | Look up the current US import duty on one HTS product from one country — the HTS column rate (MFN, trade-agreement…). |
| [`monitor-energy-disruptions`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/monitor-energy-disruptions/SKILL.md) | Retrieve the curated energy disruption event log for pipelines and storage facilities. |
| [`monitor-health-alerts`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/monitor-health-alerts/SKILL.md) | Retrieve disease outbreak alerts and PM2.5 air-quality health warnings. |
| [`monitor-internet-outages`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/monitor-internet-outages/SKILL.md) | Retrieve detected internet outages (Cloudflare Radar) with country, cause, severity, and time bounds. |
| [`monitor-supply-chain-stress`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/monitor-supply-chain-stress/SKILL.md) | Retrieve current shipping market stress from carrier and freight indicators. |
| [`monitor-webcams`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/monitor-webcams/SKILL.md) | Discover webcams and recent visual context in a map viewport and resolve thumbnails or player URLs. |
| [`prepare-travel-risk-assessment`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/prepare-travel-risk-assessment/SKILL.md) | Draft a sourced travel risk assessment for an itinerary of up to 6 countries, for an analyst to review. |
| [`research-stocks`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/research-stocks/SKILL.md) | Read stock analyses and technical backtests for a ticker or watchlist. Unavailable in Claude. |
| [`scan-cyber-threats`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/scan-cyber-threats/SKILL.md) | Retrieve active cyber-threat intelligence — malware IOCs, C2 infrastructure, and CISA known-exploited vulnerabilities. |
| [`trace-trade-flows`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/trace-trade-flows/SKILL.md) | Retrieve strategic UN Comtrade commodity flows with anomaly flags. Use when the user asks who trades a critical commodity. |
| [`track-climate-hazards`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/track-climate-hazards/SKILL.md) | Retrieve climate-relevant disaster events, anomalies, and climate news (floods, cyclones, …). |
| [`track-conflict-events`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/track-conflict-events/SKILL.md) | Retrieve geolocated armed-conflict events (UCDP) with parties, fatality estimates, and violence type. |
| [`track-earthquakes`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/track-earthquakes/SKILL.md) | Retrieve recent earthquakes (USGS) with magnitude, depth, location, and a concern score that flags proximity to nuclear sites. |
| [`track-military-flights`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/track-military-flights/SKILL.md) | Retrieve tracked military aircraft positions (adsb.lol + Wingbits) with callsign, type, operator, altitude, and activity. |
| [`track-tariff-trends`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/track-tariff-trends/SKILL.md) | Retrieve a country's average applied tariff over time — the MFN rate on all products, or the rate it applies on given partners. |
| [`track-unrest-events`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/track-unrest-events/SKILL.md) | Retrieve seeded protest, riot, strike, and civil unrest events. |
| [`track-vessel-traffic`](https://github.com/koala73/worldmonitor/blob/HEAD/skills/track-vessel-traffic/SKILL.md) | Retrieve a point-in-time AIS vessel-traffic snapshot with disruption candidates and optional tanker overlay. |

## Agents (0)

_No agents found._
