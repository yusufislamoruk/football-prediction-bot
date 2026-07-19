# Automated Football Match Prediction System
## Final Project Roadmap — Single Source of Truth

---

## 0. About This Document

This is the definitive reference for this project. It reflects the final, realistic scope after extensive back-and-forth, course-correction, and real-world verification (actual data downloaded, actual API responses checked, actual constraints discovered — not assumptions). Read this in full before starting any new phase, in any new conversation, with any tool (Claude Code, Claude Chat, or otherwise).

**This document also encodes an important workflow decision made late in planning: the owner will not write the code themselves. The AI writes the code. The owner reads, understands, tests, and approves.** This is a deliberate, considered choice (not the original plan — see Section 2), and it comes with one non-negotiable constraint described in Section 3: code must be delivered in small, digestible increments, never as large dumps.

This document also intentionally records not just *what* we're building, but *why* each decision was made, including ideas we tried and rejected. That history matters — it prevents re-litigating settled decisions and re-introducing complexity that was deliberately removed.

---

## 1. What This Project Is

A system that predicts the outcome (Home Win / Draw / Away Win) of today's matches across 5 major football leagues — Premier League, Bundesliga, Serie A, La Liga, and Turkish Süper Lig — using a machine learning model trained on historical match data, and **automatically publishes** those predictions as public social media posts (e.g., "Beşiktaş 32.8% / Draw 23.2% / Galatasaray 44.0%") once per day, without manual intervention.

The system also tracks its own accuracy over time and periodically posts honest, public summaries of how well its predictions actually performed.

---

## 2. Why This Project — The Real Motivation

This section exists because earlier drafts of this project failed a basic test and had to be redesigned. Keep this reasoning in mind whenever a new feature is proposed.

- **Learning classical ML properly, end-to-end, on a real messy problem** — not a clean textbook dataset. The learning model has changed (see 2.1/2.2) but the learning *goal* has not: the owner must finish this project able to explain, in depth, why every design decision was made.
- **A real project must produce a real, standalone artifact.** An earlier version of this plan (a generic, over-engineered "ML experiment platform," and later an 18-phase MLOps-heavy plan) was rejected specifically because *it didn't solve a problem, didn't run on its own, and had no real output the owner could point to.* This is the single most important lesson driving this project's shape: **automation and a genuine daily output are not optional nice-to-haves — they are the entire point.**
- **Verifiable, public accountability.** A live account with months of daily predictions and an honestly reported accuracy record is something no amount of "I built a model in a notebook" can replicate. This is the project's strongest asset.
- **Learning real software engineering habits**, not just model-fitting: data pipelines, testing, experiment tracking, scheduled automation, and honest evaluation against a real-world benchmark (bookmaker odds).

### 2.1 The Owner's Role (the person running this project)

**This role changed partway through planning. The original plan had the owner write all code with AI guidance. That plan is no longer in effect.** The owner now:

- **Reads and studies every explanation before any code is written**, and asks questions until the underlying concept (why ELO works the way it does, why time-aware validation matters, why a given test exists) is genuinely understood — not just accepted.
- **Reviews every piece of code the AI produces**, ideally line by line, and asks for clarification on anything unclear before approving it.
- **Runs the code and the tests themselves**, and reports back what happened — the AI is not assumed to have execution access to the owner's actual environment unless using a tool that provides it.
- Makes every domain decision (which teams are "big"/"mid" tier, which leagues to include, when to accept a trade-off, budget decisions).
- Owns the public accounts (Bluesky/X) and all associated credentials.
- Is expected to say "I don't understand this part" freely and often — this is not a sign of failure, it is the entire point of reading instead of writing.

### 2.2 The Assistant's Role (Claude, in any future conversation)

- **Writes the code** — but see Section 3 for the hard constraint on how it must be delivered.
- **Teaches the underlying concept before or alongside every piece of code** — the same way backward elimination, p-values, regularization, and ELO were explained conceptually earlier in this project's planning, before any implementation was discussed.
- Explains **what each piece of code does, why it's structured that way, and how it connects to the rest of the system** — every single time, not just on request.
- Reviews its own output against the three core principles (Section 4) before presenting it.
- Never assumes a piece of code is "done" until the owner has confirmed they understand it — understanding, not just working code, is the deliverable.
- Pushes back on scope creep. Every past instance of "let's also add X" in this project's history was evaluated against the three principles below — new conversations must do the same, not default to adding things because they sound impressive.

---

## 3. Code Delivery Discipline (Hard Constraint — Read This Before Writing Any Code)

This section exists because of one explicit instruction from the owner: **the AI must never produce huge chunks of code in a single pass.** This is not a style preference — it is a hard rule, because the owner's understanding depends on being able to absorb each piece before the next one arrives.

### 3.1 The Rule

- **One function, one class, or one small logical unit per code delivery.** Not one file. Not one phase. One *unit*.
- As a rough guide, a single code delivery should rarely exceed **~40–60 lines**, and should almost always represent something the owner can read fully in one sitting without losing track.
- If a file needs 5 functions, that is **5 separate deliveries**, each followed by an explanation, not one delivery containing all 5.
- If a phase needs 3 files, that is **built file by file, function by function within each file** — never "here is the whole phase, go read it."
- Tests for a function are written **immediately after that function**, as part of the same small step — not batched at the end of a phase.

### 3.2 The Pattern for Every Single Piece of Code

1. **Explain the concept first**, in plain language, before any code appears (e.g., "before writing the ELO update function, here's how ELO rating updates conceptually work...").
2. **Write the one small unit of code.**
3. **Explain what the code just written does, line by line or in logical groups**, and how it fits into the surrounding system.
4. **Stop and let the owner respond** — with questions, confirmation, or a request to re-explain — before moving to the next unit.

### 3.3 What This Means in Practice

- A "Definition of Done" checklist item is **never** satisfied by one giant code dump that technically contains everything. It is satisfied by a series of small, explained, owner-approved steps that collectively add up to the full requirement.
- If asked to "just write Phase 1," the correct response is to **start with the first function of Phase 1**, explain it, and stop — not to produce the entire phase's codebase at once.
- This will make the project take more conversational turns than a "write it all" approach would. **This is intentional and correct** — it is the entire point of the owner's chosen role (Section 2.1).

---

## 4. The Three Core Principles

Every function, module, and design decision in this project must satisfy all three. When reviewing code (AI self-review before presenting, or owner review after), explicitly check against the test question for each.

### DRY — Don't Repeat Yourself
The same logic must never be written twice. Feature calculations, backward-elimination-style logic, metric calculations, API call wrappers — each lives in exactly one place and is imported everywhere it's needed.
**Test question:** *"Is this logic being written a second time somewhere?"*

### KISS — Keep It Simple, Stupid
No unnecessary complexity. No component is added because it "sounds impressive" — every addition must justify itself against the project's actual needs. This principle is the direct lesson learned from this project's earlier, rejected 18-phase MLOps-heavy draft, which added Docker, PostgreSQL, Celery, React, and Kubernetes-adjacent tooling to a project that didn't need any of it yet.
**Test question:** *"Will the owner understand this in 3 months? Is this the simplest thing that actually solves the problem?"*

### SRP — Single Responsibility Principle
Every function and module does exactly one thing. If a function's purpose can't be described in one sentence without the word "and," it should be split. This principle also directly reinforces Section 3 — a function that does one thing is naturally small enough to deliver and explain in one step.
**Test question:** *"Can this function's job be described in one sentence, without using the word 'and'?"*

---

## 5. Engineering Standards (Non-Negotiable From Phase 0)

### 5.1 Logging — No `print()`
All modules use a centralized logger (`src/utils/logger.py`), never bare `print()` statements. Real systems need log levels (DEBUG/INFO/WARNING/ERROR) and the ability to redirect output — `print()` provides neither.

```python
# src/utils/logger.py
import logging

def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger
```

(Note: even a small snippet like this, when actually delivered during development, should be presented alone, explained, and confirmed before the next piece — per Section 3.)

### 5.2 Configuration Management
File paths, thresholds, team-tier lists, and default hyperparameters all live in `config/config.yaml`, loaded through `src/utils/config.py`. Nothing is hardcoded inside logic modules.

```yaml
# config/config.yaml (illustrative — owner fills in real team lists)
data:
  raw_dir: "data/raw"
  processed_dir: "data/processed"
  leagues: ["E0", "D1", "I1", "SP1", "T1"]

model:
  test_size: 0.2
  random_state: 42

primary_odds_bookmaker: "B365"   # Bet365 — most complete coverage, see Section 7.3

team_tiers:
  big:
    super_lig: []       # owner fills in manually
    premier_league: []
    bundesliga: []
    serie_a: []
    la_liga: []
  mid:
    super_lig: []
    premier_league: []
    bundesliga: []
    serie_a: []
    la_liga: []

api_football:
  daily_request_soft_limit: 15   # stop making optional calls if remaining quota drops below this
```

### 5.3 Type Hints and Docstrings
Every function has type hints and a short docstring explaining purpose, arguments, and return value. This also directly supports the owner's reading-based workflow — a well-documented small function is exactly what Section 3 requires.

### 5.4 Git Discipline
- One feature branch per phase: `feature/phase-0-setup`, `feature/phase-1-features`, etc.
- Descriptive commit messages (`feat: add ELO rating calculation`, `fix: normalize Turkish team names`).
- Merge to `main` only when a phase's Definition of Done (Section 10) is fully met — including the owner's confirmed understanding of each piece, not just passing tests.
- Repository must receive **at least one commit within any 60-day window**, or GitHub silently disables scheduled workflows (see Section 9.1).

---

## 6. Technology Stack

| Layer | Tool | Why |
|---|---|---|
| Language | Python 3.11+ | |
| Data processing | pandas, numpy | |
| Classical ML | scikit-learn | |
| Statistical model | statsmodels | Poisson model, OLS/Logit-style backward elimination |
| Explainability | SHAP | Phase 6 |
| Experiment tracking | MLflow (local, no server needed) | Every training run's params/metrics tracked — Phase 2 onward |
| Hyperparameter tuning | Optuna | Bayesian search, Phase 8 |
| Testing | pytest | Especially data-leakage tests |
| Config | YAML | See Section 5.2 |
| Historical data source | football-data.co.uk (manual download, see Section 7.1) | |
| Live data source | API-Football (api-sports.io), free tier | See Section 7.2 |
| Publishing | Bluesky (`atproto` Python package) — free; X (Twitter) API — optional, small real cost | See Section 8 |
| Automation | GitHub Actions (scheduled workflow) | See Section 9 |
| Prediction record-keeping | Git-committed log file (JSONL/CSV), **not** a database | See Section 9.3 — deliberate simplification |
| Version control | Git + GitHub | |

### 6.1 What We Deliberately Did NOT Include, and Why

An earlier draft of this project included Docker, PostgreSQL, FastAPI, a Streamlit dashboard, Celery, CI/CD pipelines beyond basic testing, and even a React frontend. All of that was removed once the project's real shape (a fully automated, headless daily bot with no user-facing app) became clear. None of these tools solve a problem this project actually has:

- **No Docker** — GitHub Actions already provides a clean, ephemeral execution environment; there is no persistent service to containerize.
- **No database** — a git-committed log file provides everything needed (Section 9.3), plus a stronger transparency guarantee.
- **No FastAPI / Streamlit** — there is no external consumer or dashboard user; the "product" is the public social media account itself.
- **No Celery / async task queues** — there is no long-running job that needs a task queue; one daily script run is sufficient.

If this project's shape changes later, these could be reconsidered — but they are explicitly out of scope for the current design, and adding them without a real driving need would violate KISS.

---

## 7. Data Sources — Verified, Not Assumed

Everything in this section was checked against real downloaded data or real API responses during this project's planning — not taken from marketing pages.

### 7.1 Historical Training Data — football-data.co.uk

Downloaded manually (via VPN, since the site is blocked from the owner's location) for all 5 leagues, 4 seasons each (roughly 2022/23 through 2025/26). File codes: `E0` (Premier League), `D1` (Bundesliga), `I1` (Serie A), `SP1` (La Liga), `T1` (Süper Lig).

**Verified findings:**
- **131 common columns** across all 5 leagues — T1 is missing only the `Referee` column compared to the others. This means a single merge function can handle all 5 leagues (DRY).
- **Süper Lig has full odds coverage**, including Bet365, Pinnacle, Betfair Exchange, Max/Avg aggregates across bookmakers, over/under 2.5 goals, Asian Handicap, and **closing odds** for all of the above. This was a genuine open question earlier in planning (API-Football showed `odds: false` for Süper Lig) — resolved in Süper Lig's favor once the original source was checked directly.
- **Bet365 (`B365H`/`B365D`/`B365A`) is the most reliably populated odds column** (~0% missing in nearly all files) and is designated the **primary odds source** for this project. Pinnacle (`PSH`/`PSD`/`PSA`) has significant gaps in the most recent season for multiple leagues (44–57% missing) — use only as a secondary/optional signal, never as the primary comparison benchmark.
- **Team counts in Süper Lig varied historically** (19 teams in 2022/23, 20 in 2023/24, 19 in 2024/25, 18 in 2025/26). Going forward, the league is confirmed to remain at **18 teams** — this can be assumed for forward-looking design decisions, but historical data processing code must still read team counts dynamically per season rather than hardcoding a number, since the historical seasons genuinely varied.
- **Turkish team names in the CSVs are transliterated without diacritics** (e.g., `Karagumruk` not `Karagümrük`, `Buyuksehyr` not `Büyükşehir`, `Genclerbirligi` not `Gençlerbirliği`). API-Football's live data will very likely use different spellings. **A team-name normalization mapping is a required, concrete task in Phase 0** — this is not optional cleanup, it is load-bearing for the whole pipeline.
- The oldest of the 4 downloaded seasons per league has slightly more missing data than the others (expected and acceptable — not a blocker).

**Champions League data exists on football-data.co.uk** in a separate section but was not retrieved and is **explicitly out of scope for the initial version**. Adding it later is not a simple data-add — it requires redesigning ELO to be **league-independent** (a team's rating currently resets per domestic league; Champions League participants play across two competitions simultaneously with one real underlying strength). This is a meaningful, multi-day redesign task, not a quick extension, and should be planned as its own mini-phase if pursued later.

### 7.2 Live Data — API-Football (api-sports.io)

Used for: today's fixtures, yesterday's results (to keep ELO/form current), injuries/suspensions, and team/league IDs. **Not used for historical odds** (see below) and **not used for `/predictions`** (API-Football's own built-in prediction algorithm is a competing product to this project's own model and must never be surfaced alongside it — this would be conceptually incoherent).

**Verified constraints:**
- Free tier: **100 requests/day**, resets at 00:00 UTC, access to all endpoints (no feature gating by plan — only volume and historical depth differ).
- **Hard budget rule: this project will never pay for API-Football.** This is a firm constraint, not a soft preference. If free-tier quota becomes insufficient, the system must degrade gracefully (skip optional calls) rather than upgrade to a paid plan.
- Confirmed via official docs: exceeding the daily quota simply causes requests to fail with an error — **it does not result in any charge.** The $0 constraint is effectively self-enforcing.
- Realistic daily usage estimate (fixtures + yesterday's results across 5 leagues + injury checks for popular matches only): roughly 20–30 requests on a busy day, comfortably under the 100/day cap.
- Requests should check the `x-ratelimit-requests-remaining` response header before making **optional** calls (e.g., injury lookups) and skip them if remaining quota drops below a configured threshold (`api_football.daily_request_soft_limit` in config). This makes the "never pay" rule enforced in code, not just in intention.
- **Odds data from this API cannot be used for historical backtesting**, regardless of what the `coverage.odds` flag shows per league: the `/odds` endpoint only retains the **last 7 days** of data by design. This is why Section 7.1 (football-data.co.uk) is the sole source for Phase 9's backtest.
- Shared-IP environments (which GitHub Actions runners effectively are) are flagged by API-Football's own documentation as a potential source of unexpected rate-limiting, since abuse protection may count traffic across all users sharing an IP range. This is a known, accepted risk for this project, not a blocker — monitor for it, don't pre-solve it.

### 7.3 A Note on Data Consistency

The odds figures used for backtesting (from football-data.co.uk, timing unclear — "pre-closing" per the source's own notes) and the odds figures that would be available live (from API-Football, near-kickoff) are **not perfectly time-aligned**. This is an honest, acknowledged limitation of any comparison in Phase 9 — the backtest is directionally meaningful but not a perfect apples-to-apples comparison. State this limitation explicitly whenever backtest results are reported; do not overstate confidence.

---

## 8. Match Selection Logic — Popularity-Weighted, Not Exhaustive

The system does **not** predict or publish every match played on a given day. Publishing a prediction for two clubs with no real fanbase interest adds nothing (owner's explicit judgment call, and a correct one — this keeps the public feed relevant and prevents diluting engagement).

### 8.1 Two-Tier Team Classification

The owner manually maintains two lists per league in `config.yaml`: `big` (major clubs with wide fan interest — e.g., Galatasaray, Fenerbahçe, Beşiktaş, Trabzonspor for Süper Lig) and `mid` (moderately followed clubs). Any team not on either list is implicitly "small."

### 8.2 Selection Rule

```python
def should_publish(home_team: str, away_team: str, big_teams: set[str], mid_teams: set[str]) -> bool:
    """Decides whether a match is popular enough to warrant a public prediction post.

    Returns True if either team is in the 'big' tier, or if both teams are
    at least in the 'mid' tier. Matches between a mid-tier team and an
    unlisted (small) team, or between two unlisted teams, are not published.
    """
    if home_team in big_teams or away_team in big_teams:
        return True
    if home_team in mid_teams and away_team in mid_teams:
        return True
    return False
```

This lives in its own module (`src/publishing/match_selector.py`) — a single, easily testable function with one clear job (SRP), and a good concrete example of the kind of small unit Section 3 describes: this entire function, plus its explanation, plus its tests, is one appropriately-sized delivery — not something to bundle with four other functions.

### 8.3 Practical Effect on Data Quality Concerns

Because popularity-based selection naturally favors clubs with long histories and abundant data, the earlier plan to separately filter out "cold start" teams (newly promoted clubs with thin history) is now largely redundant — big and mid-tier teams essentially never suffer from this problem. This simplification is a direct, positive side effect of the popularity-first decision.

---

## 9. Automation

### 9.1 Scheduling — GitHub Actions

A scheduled workflow (`on.schedule.cron`) runs once daily, well before typical match kickoff times.

**Known, accepted limitations (verified from GitHub's own documentation and community reports), not blockers for this use case:**
- Scheduled workflows are **best-effort**, not exact — delays of 5–30 minutes are common, longer delays possible during platform-wide incidents. This is irrelevant for a "once a day, hours before kickoff" job.
- GitHub **silently disables** scheduled workflows if the repository has no commits/PRs/issues for 60 consecutive days.
- Every scheduled workflow must also declare `workflow_dispatch:` alongside `schedule:`, enabling manual triggering for testing and recovery.
- GitHub does **not** notify on scheduled workflow failure by default — see 9.2.

### 9.2 Failure Notification (Required, Not Optional)

Because GitHub Actions failures are silent, the workflow must include an explicit notification step (a simple webhook call, e.g., to a free service or a Discord/Slack webhook) on failure. Without this, the bot could silently stop posting for weeks without anyone noticing.

### 9.3 Prediction Record-Keeping — Git Log, Not a Database

Every day's predictions are appended to a simple log file (`logs/predictions_log.jsonl` or similar), committed to the repository as part of the same automated workflow run.

**This was a deliberate simplification from an earlier plan that used SQLite/PostgreSQL.** The git-committed log approach is not just simpler (KISS) — it is arguably *more* rigorous than a database for this specific purpose: **Git's own commit history provides a tamper-evident, timestamped record** that a prediction was genuinely made on a given date, before the match was played. This is a stronger, more verifiable accountability mechanism than a database row with a `created_at` field that could, in principle, be edited after the fact.

Match outcomes are appended to the same (or a linked) log once results are known, enabling:
- Per-match accuracy tracking
- Weekly/monthly honest public summary posts (e.g., "This week's actual hit rate was X%")

### 9.4 Timezone Handling

GitHub Actions cron runs in UTC; Süper Lig matches run on Turkey time, Premier League on UK time, etc. The daily fixture-fetch step must query a **wide UTC window** (roughly 24–36 hours) to avoid missing late-kickoff matches that fall awkwardly across a UTC day boundary, and convert to local time only at the display/formatting stage.

### 9.5 Handling "No Popular Matches Today"

Not every day has fixtures in all 5 leagues, and not every fixture clears the popularity bar (Section 8). The daily script must treat "nothing to publish today" as a **normal, successful outcome** — log it and exit cleanly — not as an error.

### 9.6 The Daily Pipeline — Full Sequence

This is the critical sequence that was missing from earlier drafts of this plan and had to be added:

```
1. Fetch yesterday's results (all 5 leagues) → update ELO/form tables
   [This step was originally missing entirely — without it, ELO/form
    silently goes stale the moment the season starts.]
2. Fetch today's fixtures (all 5 leagues, wide UTC window)
3. Apply popularity filter (Section 8)
4. For each selected match: fetch injuries/suspensions (budget-guarded, Section 7.2)
5. Compute live features (form, ELO — same functions used in training, per DRY)
6. Run model, get probabilities
7. Format prediction text
8. Post to Bluesky (and X, if enabled — see Section 6)
9. Append to prediction log, commit to repo
10. (Weekly/monthly) Post accuracy summary
```

---

## 10. Publishing Layer

### 10.1 Bluesky — Default, Free

Uses the `atproto` Python package. No API cost, no rate-limit surprises. This is the **primary, default platform** for this project given the project's hard "never pay" stance on infrastructure costs.

```python
from atproto import Client
client = Client()
client.login('handle.bsky.social', 'app-password')
client.send_post('Beşiktaş 32.8% / Draw 23.2% / Galatasaray 44.0%')
```

### 10.2 X (Twitter) — Optional, Small Real Cost

As of the API's 2026 pay-per-use pricing, posting costs roughly $0.015 per link-free post. At this project's expected volume (a handful of posts per day), the monthly cost is on the order of a few dollars — **not zero**, and therefore **not enabled by default**. Whether to enable dual-posting to X is an explicit decision the owner must make consciously, separate from the API-Football "never pay" rule, which applies specifically to the data API, not to this publishing choice.

### 10.3 Required Bio/Disclaimer

The account's profile must clearly state that predictions are for informational/educational purposes and are not betting advice, both as good practice and to align with platform content policies around gambling-adjacent content.

---

## 11. Folder Structure

```
football-prediction-bot/
│
├── PROJECT_ROADMAP.md              <- this file
├── README.md
├── requirements.txt
├── .gitignore
├── .github/
│   └── workflows/
│       ├── daily_prediction.yml    <- the core scheduled automation (Section 9)
│       └── ci.yml                  <- runs pytest on every push
│
├── config/
│   └── config.yaml                 <- all constants, team tier lists (Section 5.2)
│
├── data/
│   ├── raw/
│   │   ├── premier_league/         <- E0 season CSVs
│   │   ├── bundesliga/             <- D1
│   │   ├── serie_a/                <- I1
│   │   ├── la_liga/                <- SP1
│   │   └── super_lig/              <- T1
│   ├── processed/                  <- cleaned, merged, team-names normalized
│   └── features/                   <- final engineered feature sets
│
├── src/
│   ├── data/
│   │   ├── clean.py
│   │   ├── merge.py
│   │   └── team_name_mapping.py    <- CSV names <-> API-Football names (Section 7.1)
│   │
│   ├── features/
│   │   ├── elo.py                  <- must handle variable historical team counts
│   │   ├── form.py
│   │   └── head_to_head.py
│   │
│   ├── modeling/
│   │   ├── feature_selection.py
│   │   ├── train.py
│   │   ├── evaluate.py
│   │   ├── calibration.py
│   │   ├── poisson_model.py
│   │   ├── explainability.py       <- SHAP; team identity NEVER used as a raw feature
│   │   └── ensemble.py
│   │
│   ├── validation/
│   │   └── time_series_split.py
│   │
│   ├── betting/
│   │   ├── odds_loader.py          <- Bet365 columns primary, see 7.1/7.3
│   │   └── backtest.py
│   │
│   ├── fairness/
│   │   └── subgroup_analysis.py
│   │
│   ├── live/
│   │   ├── api_football_client.py  <- includes budget-guard logic (7.2)
│   │   └── live_features.py        <- same feature functions as training, called live (DRY)
│   │
│   ├── publishing/
│   │   ├── match_selector.py       <- Section 8
│   │   ├── formatter.py            <- turns probabilities into post text
│   │   ├── bluesky_publisher.py
│   │   └── x_publisher.py          <- optional, see 10.2
│   │
│   └── utils/
│       ├── config.py
│       └── logger.py
│
├── notebooks/                      <- exploration only, never production logic
│
├── tests/
│   ├── test_data_cleaning.py
│   ├── test_feature_leakage.py     <- most critical test file in the project
│   ├── test_modeling.py
│   ├── test_match_selector.py
│   └── test_api_football_client.py
│
├── models/                         <- trained model artifacts
├── mlruns/                         <- MLflow local tracking data
├── docs/
│   └── MODEL_CARD.md
│
├── logs/
│   └── predictions_log.jsonl       <- Section 9.3, committed daily
│
└── run_daily.py                    <- entry point called by the GitHub Actions workflow
```

---

## 12. Phase-by-Phase Roadmap

Each phase has a Definition of Done. Do not proceed to the next phase until all boxes are checked. **Remember: every phase is built through the small-increment process in Section 3, regardless of how the phase is summarized here.**

### Phase 0 — Setup, Historical Data, Cleaning
- Set up folder structure, `config.yaml`, `logger.py`.
- Clean and merge the 5 leagues' historical CSVs (already downloaded).
- Build the team-name normalization mapping (CSV transliterated names → proper names).
- **Definition of Done:**
  - [ ] `data/processed/all_matches.csv` exists, all 5 leagues merged
  - [ ] Team-name mapping dictionary covers every team seen in the 4 downloaded seasons per league
  - [ ] No `print()` anywhere; logger used throughout
  - [ ] `tests/test_data_cleaning.py` has at least 3 real tests
  - [ ] Owner has read and can explain every function written in this phase

### Phase 1 — Feature Engineering
- ELO (must dynamically handle historical variable team counts), rolling form, head-to-head history.
- Every feature must be computed using only information available **before** the match date — no leakage.
- **Definition of Done:**
  - [ ] `tests/test_feature_leakage.py` explicitly asserts no feature uses post-match information — this is the single most important test file in the project
  - [ ] Feature set is versioned/labeled
  - [ ] Owner can explain, unprompted, why data leakage matters and how each feature avoids it

### Phase 2 — Baseline Models, Experiment Tracking, Test Infrastructure
- LogisticRegression, DecisionTree, RandomForest for 3-class classification.
- MLflow logs every training run's parameters and metrics.
- Compare against a naive baseline (e.g., "always predict home win").
- **Definition of Done:**
  - [ ] `mlflow ui` shows at least 5 distinct experiment runs
  - [ ] Model clears the naive baseline by a meaningful margin
  - [ ] `tests/test_modeling.py` covers training/prediction shape and type

### Phase 3 — Time-Aware Validation
- Replace random `train_test_split` with `TimeSeriesSplit` / walk-forward validation.
- **Definition of Done:**
  - [ ] Phase 2 models re-evaluated with time-aware splitting, logged separately in MLflow
  - [ ] Written comparison of random-split vs time-aware results

### Phase 4 — Probability Calibration
- Brier Score, log loss, `CalibratedClassifierCV`, calibration curves.
- **Definition of Done:**
  - [ ] Calibrated vs uncalibrated comparison logged in MLflow
  - [ ] Calibration curve saved under `docs/`

### Phase 5 — Statistical Model (Poisson)
- Attack/defense strength Poisson model, compared against the ML models.
- **Definition of Done:**
  - [ ] Poisson model logged as a distinct model type in MLflow
  - [ ] Written comparison: ML vs statistical approach

### Phase 6 — Explainability (SHAP)
- Global and per-match SHAP explanations for the best model.
- **Hard rule:** raw team identity is never used as a one-hot feature — only derived numeric features (ELO, form, etc.) are fed to the model.
- **Definition of Done:**
  - [ ] SHAP summary plot saved
  - [ ] At least 3 individual match explanations produced and interpreted

### Phase 7 — Ensemble / Stacking
- **Definition of Done:**
  - [ ] Ensemble result compared against best single model in MLflow
  - [ ] Written conclusion on whether ensembling was actually worth the added complexity (KISS check)

### Phase 8 — Hyperparameter Optimization (Optuna)
- **Definition of Done:**
  - [ ] Optuna trials logged to MLflow
  - [ ] Final tuned model saved under `models/`

### Phase 9 — Bookmaker Backtest (the project's most distinctive analytical component)
- Compare the model's calibrated probabilities against Bet365's implied probabilities (from football-data.co.uk historical odds — Section 7.1/7.3) across historical seasons.
- Simulate a simple value-betting strategy for illustrative purposes (this is analysis, not a live betting system).
- **Definition of Done:**
  - [ ] Model Brier Score vs bookmaker-implied Brier Score compared, honestly reported
  - [ ] Backtest simulation produces a cumulative result chart
  - [ ] The timing-mismatch caveat (Section 7.3) is explicitly stated in the write-up
  - [ ] Results are reported without overstating — "did the model beat the market" gets a direct, honest yes/no/partial answer

### Phase 10 — Model Card & Fairness Notes
- Document intended use, known limitations, and performance across subgroups.
- **Definition of Done:**
  - [ ] `docs/MODEL_CARD.md` complete

### Phase 11 — Live Data Integration
- API-Football client with budget-guard logic (Section 7.2), yesterday's-results fetch (Section 9.6 step 1), fixture fetch, injury fetch.
- Team-name normalization applied here — **must fail loudly** (not silently) if an unrecognized team name appears.
- **Definition of Done:**
  - [ ] `src/live/api_football_client.py` respects the daily soft-limit guard
  - [ ] Unmapped team names raise a clear, logged error
  - [ ] `tests/test_api_football_client.py` covers the budget-guard logic with mocked responses

### Phase 12 — Match Selection
- Implement Section 8's logic.
- **Definition of Done:**
  - [ ] `tests/test_match_selector.py` covers all 4 tier combinations

### Phase 13 — Prediction Formatting & Publishing
- Bluesky (default) + optional X.
- **Definition of Done:**
  - [ ] A test post successfully publishes to Bluesky
  - [ ] Bio/disclaimer is set on the account (Section 10.3)

### Phase 14 — Automation
- GitHub Actions scheduled workflow, `workflow_dispatch` fallback, failure notification (Section 9.2).
- **Definition of Done:**
  - [ ] Workflow runs successfully on a manual trigger
  - [ ] Workflow runs successfully on an actual scheduled trigger (verified, not assumed)
  - [ ] Failure notification tested by deliberately breaking something once

### Phase 15 — Accountability Log & Summaries
- Git-committed prediction log (Section 9.3), weekly/monthly honest accuracy summary posts.
- **Definition of Done:**
  - [ ] `logs/predictions_log.jsonl` is being committed daily by the automated workflow
  - [ ] At least one weekly summary post successfully published

### Phase 16 (Deferred, Not Scheduled) — Champions League Expansion
- Requires league-independent ELO redesign (Section 7.1). Not part of the current roadmap. Revisit only after Phase 15 is stable and running unattended for a meaningful period.

---

## 13. Realistic Time Estimate

| Phase(s) | Estimated Hours |
|---|---|
| 0–1 (setup, data, features) | 35–45 |
| 2–3 (baseline models, validation) | 18–23 |
| 4–8 (calibration, Poisson, SHAP, ensemble, tuning) | 28–36 |
| 9–10 (backtest, model card) | 19–26 |
| 11–13 (live integration, selection, publishing) | 25–31 |
| 14–15 (automation, accountability log) | 14–18 |
| Debugging / rework buffer (~15–20%) | 25–30 |
| **Total** | **~190–220 hours** |

**Note on this estimate under the new workflow:** these hours were originally estimated assuming the owner writes the code. With the AI now writing code in small, explained increments (Section 3), raw coding time drops, but conversational/explanation time increases proportionally — the total time is expected to land in a similar range, possibly slightly less, but should not be assumed to shrink dramatically. Understanding still takes real time, regardless of who types the code.

At a moderate pace (10–12 hours/week, alongside separate parallel ML learning), this realistically spans **4 to 4.5 months**.

---

## 14. Honest, Known Limitations (State These Openly, Don't Hide Them)

- **Dataset size is modest.** ~7,000 historical matches across 5 leagues, further reduced by time-aware validation splitting. Reported accuracy figures carry real uncertainty; this should be acknowledged, not glossed over.
- **Backtest odds timing is not perfectly aligned** with what live odds would show at prediction time (Section 7.3).
- **Beating bookmakers is genuinely very difficult** — professional odds-setters have strong incentives and resources. The honest, expected outcome of Phase 9 is "the model did not beat the market, but here's how close it got and why" — not a triumphant "we beat Bet365" claim.
- **Pre-season quiet period.** Süper Lig's 2026/27 season starts August 16; other leagues start around the same time. If this project is completed before then, there will be a window with few or no matches to publish. Plan a **dry-run test** using historical fixtures/dates to validate the automation pipeline before the live season provides real test cases.
- **Champions League is out of scope** (Section 7.1) — do not attempt to bolt it on without the ELO redesign it requires.
- **Code-review overhead is real.** Because the owner did not write the code, catching subtle bugs depends entirely on careful reading and testing. This is a genuine trade-off of the chosen workflow (Section 2) and should be taken seriously — "I approved it because it looked fine" is not the same as "I understood and verified it."

---

## 15. Progress Tracking

| Phase | Topic | Status | Started | Finished | Notes |
|---|---|---|---|---|---|
| 0 | Setup, historical data, cleaning | Done | 2026-07-16 | 2026-07-17 | 6 leagues (added Ligue 1), 5 seasons, 10658 matches |
| 1 | Feature engineering | Done | 2026-07-18 | 2026-07-18 | ELO + form(5) + H2H; features_v1.csv (10658x37); perturbation leakage tests |
| 2 | Baseline models + MLflow | Done | 2026-07-18 | 2026-07-18 | LogReg best: 53.0% acc / 0.988 LL vs naive 43.9% / 1.072; DT overconfidence lesson; 18 MLflow runs |
| 3 | Time-aware validation | Done | 2026-07-19 | 2026-07-19 | Chronological holdout; LogReg 51.1% / 1.001 vs naive 43.4% / 1.075; random split flattered ~2 pts; see docs/split_comparison.md |
| 4 | Probability calibration | Not started | | | |
| 5 | Poisson statistical model | Not started | | | |
| 6 | SHAP explainability | Not started | | | |
| 7 | Ensemble/stacking | Not started | | | |
| 8 | Hyperparameter tuning (Optuna) | Not started | | | |
| 9 | Bookmaker backtest | Not started | | | |
| 10 | Model card & fairness | Not started | | | |
| 11 | Live data integration | Not started | | | |
| 12 | Match selection | Not started | | | |
| 13 | Prediction formatting & publishing | Not started | | | |
| 14 | Automation (GitHub Actions) | Not started | | | |
| 15 | Accountability log & summaries | Not started | | | |
| 16 | Champions League (deferred) | Not scheduled | | | |

---

## 16. Final Note

This plan went through multiple rounds of honest revision — an over-scoped, buzzword-heavy MLOps platform was proposed and rejected; a "does this actually solve anything" test led to the current automated, accountable, publicly-verifiable bot design; real data was downloaded and inspected rather than assumed; real API limits were checked against documentation rather than guessed; and, most recently, the core workflow itself changed from "owner codes, AI guides" to "AI codes, owner reads and understands" — with Section 3's strict small-increment rule as the safeguard that makes this second model actually compatible with genuine learning.

**When evaluating any future addition to this project, apply the same scrutiny that produced this document:** check the actual constraint, don't assume; ask whether it's solving a real problem, not just sounding impressive; default to the simplest version that works; and never let a single code delivery outrun the owner's ability to actually read and understand it.
