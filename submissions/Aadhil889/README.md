Signal Desk

Participant
Name: Mohammed Aadhil
GitHub: @Aadhil899
Team: Solo
Teammates:None

Project
Repository:https://github.com/Aadhil899/SignalDesk
Demo : https://signal-desk-five-woad.vercel.app/
video: https://www.youtube.com/watch?v=b8P1qMWMqvM
Problem
New investors in India face a flood of tips, hype and unverified "news" with no easy way to tell evidence from noise. Most AI research tools make this worse by letting a model freely generate claims and predictions with no check on whether those claims are actually backed by a real source. Signal Desk targets that root problem directly: separating verified evidence from noise before any forecast is produced.

Approach
The core principle is that language models write the arguments, and plain code makes every decision. Evidence (market data, news, official RBI/SEBI/NSE/BSE releases, and user-submitted items or filings) is gathered, numbered and screened for prompt injection, hype and untrusted publishers before any model sees it. A bull, bear and quant analyst then debate from that same evidence, citing numbered sources. A deterministic citation checker verifies every quote and number against its source and discards unsupported claims. Only verified claims reach the judge, who outputs a calibrated probability (bounded 25-75%) that the stock beats the NIFTY 50 over four weeks. A separate risk engine (pure functions, not prompts) then builds a ₹10,00,000 paper portfolio within fixed position, sector, cash and drawdown limits.

 Tech stack
Next.js 16, React 19, TypeScript, Tailwind, Google Gemini API via `@ai-sdk/google`, Zod for schema validation, Vitest for testing, Yahoo Finance Chart API and Google News RSS for live data, pdfjs-dist for filing extraction. Deployed on Vercel.

 My contribution
I built the entire project solo, end to end. This covered the full evidence pipeline (market data and news fetchers with caching, publisher trust and hype filtering, prompt-injection screening for uploaded filings and submitted items), the multi-agent debate system (bull/bear/quant analyst prompts, structured output schemas, citation-bounded rebuttals), the deterministic citation checker that verifies every model claim against its source text, the forecast calibration logic, and the risk engine that enforces position/sector/cash/drawdown limits as pure, unit-tested functions rather than prompts. I also built the full Next.js UI (research form, stage progress, debate view, evidence panel, Judge Console, Attack Lab, portfolio panel), wrote the test suite (unit, route and component tests with accessibility checks), and set up the security hardening (CSP, rate limiting, request validation, forecast signing).

 What I learned
The hardest part wasn't getting a model to produce a forecast — it was stopping it from inventing evidence that sounded plausible. Building a deterministic, code-based citation checker that verifies every quote and number against the actual source text (rather than trusting the model's own citations) made the biggest difference in reliability. If I continued this, I'd add authenticated provenance for submitted news items instead of relying on simulated publisher metadata, and extend the universe beyond the 23-company NIFTY 50 subset.
