"""
╔══════════════════════════════════════════════════════════════════╗
║   INDIA STOCK CRASH SCREENER  —  Web Version                    ║
║   Streamlit · Free · Password Protected · Public URL            ║
╚══════════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import pandas as pd
import numpy as np
import datetime
import time

# ── page config (must be first) ────────────────────────────────────────────
st.set_page_config(
    page_title="India Crash Screener",
    page_icon="📉",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ══════════════════════════════════════════════════════════════════════════════
#  CSS — dark terminal aesthetic, sharp & professional
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── base ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #080c14;
    color: #e2e8f0;
}
.stApp { background: #080c14; }

/* ── hide streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 1.5rem 2rem 2rem; max-width: 1300px; }

/* ── inputs ── */
.stTextInput > div > div > input {
    background: #0f172a !important;
    border: 1px solid #1e3a5f !important;
    border-radius: 4px !important;
    color: #e2e8f0 !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 1rem !important;
    padding: 0.6rem 1rem !important;
}
.stTextInput > div > div > input:focus {
    border-color: #3b82f6 !important;
    box-shadow: 0 0 0 2px rgba(59,130,246,0.2) !important;
}
.stSelectbox > div > div {
    background: #0f172a !important;
    border: 1px solid #1e3a5f !important;
    border-radius: 4px !important;
    color: #e2e8f0 !important;
}

/* ── buttons ── */
.stButton > button {
    background: #3b82f6 !important;
    color: #fff !important;
    border: none !important;
    border-radius: 4px !important;
    font-family: 'Space Mono', monospace !important;
    font-weight: 700 !important;
    font-size: 0.85rem !important;
    padding: 0.55rem 1.8rem !important;
    letter-spacing: 0.05em !important;
    transition: all 0.15s ease !important;
}
.stButton > button:hover {
    background: #2563eb !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 14px rgba(59,130,246,0.35) !important;
}

/* ── metric cards ── */
div[data-testid="metric-container"] {
    background: #0f172a;
    border: 1px solid #1e293b;
    border-radius: 6px;
    padding: 1rem 1.2rem;
}

/* ── expander ── */
.streamlit-expanderHeader {
    background: #0f172a !important;
    border: 1px solid #1e293b !important;
    border-radius: 6px !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 0.82rem !important;
    color: #94a3b8 !important;
}
.streamlit-expanderContent {
    background: #0d1526 !important;
    border: 1px solid #1e293b !important;
    border-top: none !important;
}

/* ── divider ── */
hr { border-color: #1e293b !important; margin: 0.6rem 0 !important; }

/* ── spinner ── */
.stSpinner > div { border-top-color: #3b82f6 !important; }

/* scrollbar */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: #080c14; }
::-webkit-scrollbar-thumb { background: #1e3a5f; border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
#  PASSWORD GATE
# ══════════════════════════════════════════════════════════════════════════════

def check_password() -> bool:
    """Returns True if the user has entered the correct password."""

    # ── read password from Streamlit secrets (set in dashboard) ──
    # fallback to "crashscreener2026" for local testing
    try:
        correct = st.secrets["APP_PASSWORD"]
    except Exception:
        correct = "crashscreener2026"

    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False

    if st.session_state.authenticated:
        return True

    # ── login UI ──────────────────────────────────────────────────────────
    st.markdown("""
    <div style='display:flex;flex-direction:column;align-items:center;
                justify-content:center;min-height:60vh;'>
      <div style='font-family:Space Mono,monospace;font-size:2.4rem;
                  font-weight:700;color:#3b82f6;letter-spacing:-0.02em;
                  margin-bottom:0.3rem;'>
        📉 CRASH SCREENER
      </div>
      <div style='font-family:DM Sans,sans-serif;color:#64748b;
                  font-size:0.95rem;margin-bottom:2.5rem;letter-spacing:0.05em;'>
        INDIA NSE · DRAWDOWN INTELLIGENCE PLATFORM
      </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        st.markdown(
            "<p style='font-family:Space Mono,monospace;font-size:0.75rem;"
            "color:#475569;letter-spacing:0.08em;margin-bottom:0.3rem;'>"
            "ACCESS PASSWORD</p>",
            unsafe_allow_html=True)
        pwd = st.text_input("", type="password",
                            placeholder="Enter password…",
                            label_visibility="collapsed")
        if st.button("ENTER  →", use_container_width=True):
            if pwd == correct:
                st.session_state.authenticated = True
                st.rerun()
            else:
                st.error("Incorrect password.")
        st.markdown(
            "<p style='font-family:DM Sans,sans-serif;font-size:0.78rem;"
            "color:#334155;text-align:center;margin-top:1rem;'>"
            "Contact the administrator for access.</p>",
            unsafe_allow_html=True)
    return False

# ══════════════════════════════════════════════════════════════════════════════
#  KNOWLEDGE BASE
# ══════════════════════════════════════════════════════════════════════════════

CRASH_EVENTS = [
    {"label": "Harshad Mehta Scam",        "start": "1992-01-01", "end": "1993-06-30",
     "cause": "Securities scam — Harshad Mehta manipulated markets using bank receipts; collapsed when exposed",
     "type": "Domestic-Fraud",     "sector": "Broad Market"},
    {"label": "Dot-com Bust",               "start": "2000-03-01", "end": "2001-12-31",
     "cause": "Global tech bubble burst — IT/telecom overvaluation collapsed as US NASDAQ crashed",
     "type": "Global-Sector",      "sector": "IT / Telecom"},
    {"label": "2004 Election Shock",        "start": "2004-05-10", "end": "2004-06-30",
     "cause": "Unexpected BJP defeat in Lok Sabha elections triggered panic selling on policy uncertainty",
     "type": "Domestic-Political",  "sector": "Broad Market"},
    {"label": "2008 Global Financial Crisis","start": "2008-01-01", "end": "2009-03-31",
     "cause": "Lehman Brothers collapse — global credit freeze, FII mass exodus, India GDP slowdown",
     "type": "Global-Macro",        "sector": "Broad Market"},
    {"label": "2011 Euro Debt Crisis",      "start": "2011-01-01", "end": "2012-03-31",
     "cause": "European sovereign debt crisis — global risk-off, FII selling, India inflation & current account concerns",
     "type": "Global-Macro",        "sector": "Broad Market"},
    {"label": "2015–16 China Slowdown",     "start": "2015-06-01", "end": "2016-04-30",
     "cause": "China Yuan devaluation + slowdown fears + Brexit anxiety + India NPA banking crisis",
     "type": "Global-Macro",        "sector": "Banking / Metal / Realty"},
    {"label": "2016 Demonetisation",        "start": "2016-11-08", "end": "2017-03-31",
     "cause": "Sudden Rs 500/1000 note ban — severe cash crunch hit consumption, real estate and rural demand",
     "type": "Domestic-Policy",     "sector": "Realty / FMCG / Banking"},
    {"label": "IL&FS / NBFC Crisis",        "start": "2018-09-01", "end": "2019-06-30",
     "cause": "IL&FS default triggered NBFC liquidity crisis — credit markets froze, shadow banking collapsed",
     "type": "Domestic-Credit",     "sector": "NBFC / Banking / Realty"},
    {"label": "COVID-19 Crash",             "start": "2020-02-20", "end": "2020-04-30",
     "cause": "Global pandemic + national lockdown — economic standstill, earnings collapse, global recession fear",
     "type": "Global-Exogenous",    "sector": "Broad Market"},
    {"label": "2022 Rate Hike / Hindenburg","start": "2022-01-01", "end": "2022-12-31",
     "cause": "Fed + RBI aggressive rate hikes reset new-age tech valuations; Hindenburg report hit Adani group",
     "type": "Global-Macro",        "sector": "New-Age Tech / Adani Group"},
    {"label": "2026 US–Iran War",           "start": "2026-02-28", "end": "2026-12-31",
     "cause": "US–Israel strike on Iran — Strait of Hormuz disrupted, crude +60%, record FII outflow Rs 1.22L cr",
     "type": "Global-Geopolitical", "sector": "Aviation / OMC / Auto / Paints"},
]

SECTOR_MAP = {
    "HDFCBANK":"Banking","ICICIBANK":"Banking","AXISBANK":"Banking","SBIN":"Banking",
    "KOTAKBANK":"Banking","INDUSINDBK":"Banking","BANDHANBNK":"Banking","YESBANK":"Banking",
    "FEDERALBNK":"Banking","IDFCFIRSTB":"Banking","PNB":"Banking","BANKBARODA":"Banking",
    "TCS":"IT","INFY":"IT","WIPRO":"IT","HCLTECH":"IT","TECHM":"IT","LTIM":"IT",
    "PERSISTENT":"IT","COFORGE":"IT","MPHASIS":"IT",
    "MARUTI":"Auto","TATAMOTORS":"Auto","M&M":"Auto","HEROMOTOCO":"Auto",
    "BAJAJ-AUTO":"Auto","EICHERMOT":"Auto","ASHOKLEY":"Auto","TVSMOTOR":"Auto",
    "SUNPHARMA":"Pharma","DRREDDY":"Pharma","CIPLA":"Pharma","DIVISLAB":"Pharma",
    "AUROPHARMA":"Pharma","LUPIN":"Pharma","TORNTPHARM":"Pharma","ALKEM":"Pharma",
    "RELIANCE":"Energy","ONGC":"Energy","GAIL":"Energy",
    "IOC":"OMC","BPCL":"OMC","HPCL":"OMC",
    "ADANIENT":"Infra","LT":"Infra","ADANIPORTS":"Infra","GMRAIRPORT":"Infra",
    "POWERGRID":"Power","NTPC":"Power","TATAPOWER":"Power","ADANIPOWER":"Power",
    "DLF":"Realty","GODREJPROP":"Realty","OBEROIRLTY":"Realty","PRESTIGE":"Realty",
    "HINDUNILVR":"FMCG","ITC":"FMCG","NESTLEIND":"FMCG","BRITANNIA":"FMCG",
    "DABUR":"FMCG","MARICO":"FMCG","COLPAL":"FMCG",
    "TATASTEEL":"Metal","JSWSTEEL":"Metal","HINDALCO":"Metal","VEDL":"Metal","SAIL":"Metal",
    "INDIGO":"Aviation","SPICEJET":"Aviation",
    "HAL":"Defence","BEL":"Defence","BDL":"Defence","MAZDOCK":"Defence",
    "ULTRACEMCO":"Cement","SHREECEM":"Cement","ACC":"Cement","AMBUJACEM":"Cement",
    "ZOMATO":"New-Age Tech","PAYTM":"New-Age Tech","NYKAA":"New-Age Tech",
    "POLICYBZR":"New-Age Tech","DELHIVERY":"New-Age Tech",
    "ASIANPAINT":"Paints","BERGEPAINT":"Paints","PIDILITIND":"Paints",
}

SECTOR_RECOVERY = {
    "Banking":      {"speed":"Fast",     "months":"1–3",   "emoji":"🟢"},
    "IT":           {"speed":"Fast",     "months":"2–4",   "emoji":"🟢"},
    "Pharma":       {"speed":"Fast",     "months":"2–4",   "emoji":"🟢"},
    "FMCG":         {"speed":"Fast",     "months":"2–4",   "emoji":"🟢"},
    "Cement":       {"speed":"Moderate", "months":"3–6",   "emoji":"🟡"},
    "Auto":         {"speed":"Moderate", "months":"3–9",   "emoji":"🟡"},
    "Metal":        {"speed":"Moderate", "months":"3–8",   "emoji":"🟡"},
    "Paints":       {"speed":"Moderate", "months":"3–6",   "emoji":"🟡"},
    "Energy":       {"speed":"Moderate", "months":"3–6",   "emoji":"🟡"},
    "Power":        {"speed":"Moderate", "months":"3–6",   "emoji":"🟡"},
    "Infra":        {"speed":"Moderate", "months":"4–9",   "emoji":"🟡"},
    "OMC":          {"speed":"Moderate", "months":"3–8",   "emoji":"🟡"},
    "Realty":       {"speed":"Slow",     "months":"6–18",  "emoji":"🔴"},
    "Aviation":     {"speed":"Slow",     "months":"6–18",  "emoji":"🔴"},
    "New-Age Tech": {"speed":"Slow",     "months":"12–36", "emoji":"🔴"},
    "Defence":      {"speed":"Gainer",   "months":"N/A",   "emoji":"🔵"},
    "Unknown":      {"speed":"Moderate", "months":"4–12",  "emoji":"🟡"},
}

# ══════════════════════════════════════════════════════════════════════════════
#  ANALYSIS ENGINE
# ══════════════════════════════════════════════════════════════════════════════

def get_ticker(symbol: str) -> str:
    s = symbol.upper().strip()
    if s.endswith(".NS") or s.endswith(".BO"):
        return s
    return s + ".NS"

@st.cache_data(ttl=3600, show_spinner=False)
def fetch_history(ticker_str: str) -> pd.DataFrame | None:
    try:
        import yfinance as yf
        t = yf.Ticker(ticker_str)
        df = t.history(period="max")
        if df is None or len(df) < 60:
            return None
        return df
    except Exception:
        return None

def detect_drawdowns(hist: pd.DataFrame, lo=0.30, hi=0.90) -> list:
    closes = hist["Close"].dropna()
    events, in_dd = [], False
    dd_peak = dd_min = dd_peak_date = dd_min_date = None

    for i, (dt, price) in enumerate(closes.items()):
        w = max(0, i - 252)
        rolling_high = closes.iloc[w:i+1].max()
        if rolling_high == 0:
            continue
        drop = (rolling_high - price) / rolling_high

        if drop >= lo and not in_dd:
            in_dd = True
            dd_peak = rolling_high
            dd_peak_date = closes.iloc[w:i+1].idxmax()
            dd_min, dd_min_date = price, dt
        elif in_dd:
            if price < dd_min:
                dd_min, dd_min_date = price, dt
            if price >= rolling_high * 0.90:
                actual = (dd_peak - dd_min) / dd_peak
                if lo <= actual <= hi:
                    events.append({
                        "peak_date": dd_peak_date, "peak_price": round(dd_peak, 2),
                        "trough_date": dd_min_date, "trough_price": round(dd_min, 2),
                        "drawdown_pct": round(actual * 100, 1),
                        "recovery_date": dt,
                        "recovery_months": round((dt - dd_min_date).days / 30.44, 1),
                        "recovered": True,
                    })
                in_dd = False

    if in_dd and dd_peak:
        actual = (dd_peak - dd_min) / dd_peak
        if lo <= actual <= hi:
            latest = closes.iloc[-1]
            events.append({
                "peak_date": dd_peak_date, "peak_price": round(dd_peak, 2),
                "trough_date": dd_min_date, "trough_price": round(dd_min, 2),
                "drawdown_pct": round(actual * 100, 1),
                "recovery_date": None, "recovery_months": None,
                "recovered": False,
                "current_price": round(latest, 2),
                "current_date": closes.index[-1],
                "current_recovery_pct": round((latest - dd_min) / dd_min * 100, 1),
            })
    return events

def match_crash(trough_date) -> dict | None:
    td = trough_date.date() if hasattr(trough_date, "date") else trough_date
    for ev in CRASH_EVENTS:
        s = datetime.datetime.strptime(ev["start"], "%Y-%m-%d").date()
        e = datetime.datetime.strptime(ev["end"],   "%Y-%m-%d").date()
        if s <= td <= e:
            return ev
    return None

def classify(dd: dict, sector: str) -> dict:
    crash = match_crash(dd["trough_date"])
    if crash:
        affected = crash["sector"]
        if affected == "Broad Market":
            scope = "Broad Market / Sector-Wide"
        elif sector and sector.lower() in affected.lower():
            scope = f"Sector-Wide ({sector})"
        else:
            scope = f"Sector-Wide (contagion)"
        ctype = crash["type"]
        if "Global" in ctype or "Geopolitical" in ctype:
            origin = "External  ·  Global"
        elif "Domestic" in ctype:
            origin = "Internal  ·  Domestic"
        else:
            origin = "Mixed"
        return {"crash_label": crash["label"], "cause": crash["cause"],
                "scope": scope, "origin": origin}
    return {"crash_label": "Stock-Specific Event",
            "cause": "No major macro crash matched — likely earnings miss, debt stress, "
                     "management issue, or sector rotation.",
            "scope": "Stock-Specific", "origin": "Internal  ·  Company"}

def verdict(dd: dict, sector: str, cls: dict) -> dict:
    sec = SECTOR_RECOVERY.get(sector or "Unknown", SECTOR_RECOVERY["Unknown"])
    if dd["recovered"]:
        return {"label": "✅  RECOVERED", "color": "#22c55e",
                "timeline": f"Recovered in {dd['recovery_months']:.0f} months",
                "score": 5, "reasons": []}

    drop, speed = dd["drawdown_pct"], sec["speed"]
    months = sec["months"]
    score, reasons = 0, []

    if drop >= 80:
        score -= 2; reasons.append("Very deep fall (80%+) — structural damage possible")
    elif drop >= 60:
        score -= 1; reasons.append("Significant fall (60–80%) — needs strong catalyst")
    else:
        score += 1; reasons.append("Moderate fall (30–60%) — classic accumulation zone")

    if "External" in cls["origin"] or "Global" in cls["origin"]:
        score += 2; reasons.append("External trigger — company fundamentals likely intact")
    elif "Stock-Specific" in cls["scope"]:
        score -= 2; reasons.append("Stock-specific issue — higher fundamental risk")

    if speed == "Fast":   score += 2; reasons.append(f"{sector}: historically fast recovery sector")
    elif speed == "Slow": score -= 1; reasons.append(f"{sector}: historically slow recovery sector")
    elif speed == "Gainer": score += 3; reasons.append(f"{sector}: structural gainer — buy dips")

    cr = dd.get("current_recovery_pct", 0) or 0
    if cr > 25: score += 1; reasons.append(f"Already +{cr:.0f}% from trough — momentum building")

    if score >= 3:   label, color = "✅  BUY / ACCUMULATE", "#22c55e"
    elif score >= 1: label, color = "⏳  WATCH & WAIT",    "#f59e0b"
    else:            label, color = "❌  AVOID / HIGH RISK","#ef4444"

    # timeline
    trough_dt = dd["trough_date"]
    if hasattr(trough_dt, "date"): trough_dt = trough_dt.date()
    try:
        lo_m, hi_m = [int(x) for x in months.replace("N/A","0–0").split("–")]
        est_lo = trough_dt + datetime.timedelta(days=lo_m * 30)
        est_hi = trough_dt + datetime.timedelta(days=hi_m * 30)
        timeline = f"{est_lo.strftime('%b %Y')} – {est_hi.strftime('%b %Y')}"
        if datetime.date.today() > est_hi and lo_m > 0:
            timeline += "  ⚠️ Overdue"
    except Exception:
        timeline = f"~{months} months from trough"

    return {"label": label, "color": color, "timeline": timeline,
            "score": score, "reasons": reasons,
            "sec_speed": speed, "sec_months": months}

def analyze(symbol: str, lo: float, hi: float) -> dict:
    import yfinance as yf
    ticker_str = get_ticker(symbol)
    hist = fetch_history(ticker_str)
    if hist is None or len(hist) < 60:
        ticker_str = symbol.upper().strip() + ".BO"
        hist = fetch_history(ticker_str)
    if hist is None or len(hist) < 60:
        return {"error": f"Could not fetch data for **{symbol}**. "
                         "Check the NSE symbol and try again."}

    sym = symbol.upper().replace(".NS","").replace(".BO","").strip()
    sector = SECTOR_MAP.get(sym, "Unknown")
    dds = detect_drawdowns(hist, lo, hi)

    enriched = []
    for dd in dds:
        cls = classify(dd, sector)
        v   = verdict(dd, sector, cls)
        enriched.append({**dd, "cls": cls, "verdict": v})

    closes = hist["Close"].dropna()
    cp = float(closes.iloc[-1])
    w52h = float(closes.tail(252).max())
    w52l = float(closes.tail(252).min())

    # try to get company name
    try:
        t = yf.Ticker(ticker_str)
        name = t.info.get("longName", sym)
    except Exception:
        name = sym

    return {
        "symbol": sym, "name": name, "ticker": ticker_str,
        "sector": sector,
        "current_price": cp, "current_date": closes.index[-1],
        "week52_high": w52h, "week52_low": w52l,
        "from_52w_high": (cp - w52h) / w52h * 100,
        "data_years": round(len(hist) / 252, 1),
        "drawdowns": enriched,
    }

# ══════════════════════════════════════════════════════════════════════════════
#  UI HELPERS
# ══════════════════════════════════════════════════════════════════════════════

def badge(text: str, bg: str, fg: str = "#000") -> str:
    return (f"<span style='background:{bg};color:{fg};font-family:Space Mono,monospace;"
            f"font-size:0.68rem;font-weight:700;padding:3px 10px;border-radius:3px;"
            f"letter-spacing:0.05em;'>{text}</span>")

def origin_badge(origin: str) -> str:
    if "External" in origin or "Global" in origin:
        return badge("EXTERNAL · GLOBAL", "#1e3a5f", "#93c5fd")
    if "Stock" in origin:
        return badge("INTERNAL · COMPANY", "#3b1a1a", "#fca5a5")
    return badge("INTERNAL · DOMESTIC", "#3b2a10", "#fcd34d")

def scope_badge(scope: str) -> str:
    if "Stock-Specific" in scope:
        return badge("STOCK-SPECIFIC", "#2d1515", "#f87171")
    return badge("SECTOR-WIDE", "#0c2340", "#60a5fa")

# ══════════════════════════════════════════════════════════════════════════════
#  MAIN APP
# ══════════════════════════════════════════════════════════════════════════════

def main():
    # ── HEADER ────────────────────────────────────────────────────────────────
    st.markdown("""
    <div style='display:flex;align-items:baseline;gap:16px;margin-bottom:0.2rem;'>
      <span style='font-family:Space Mono,monospace;font-size:1.9rem;
                   font-weight:700;color:#3b82f6;letter-spacing:-0.02em;'>
        📉 CRASH SCREENER
      </span>
      <span style='font-family:DM Sans,sans-serif;color:#475569;
                   font-size:0.9rem;letter-spacing:0.06em;'>
        INDIA NSE · DRAWDOWN INTELLIGENCE · 1990–2026
      </span>
    </div>
    <div style='height:1px;background:linear-gradient(90deg,#3b82f6 0%,#1e293b 60%);
                margin-bottom:1.2rem;'></div>
    """, unsafe_allow_html=True)

    # ── SEARCH ROW ────────────────────────────────────────────────────────────
    c1, c2, c3, c4 = st.columns([2.5, 1.2, 0.8, 2])
    with c1:
        symbol = st.text_input("NSE SYMBOL",
                               placeholder="e.g.  RELIANCE  /  TCS  /  ICICIBANK",
                               label_visibility="visible")
    with c2:
        range_opt = st.selectbox("DRAWDOWN RANGE",
                                 ["30–90%", "30–50%", "50–70%", "70–90%", "50–90%"])
    with c3:
        st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
        run = st.button("ANALYSE", use_container_width=True)
    with c4:
        st.markdown(
            "<div style='padding:0.6rem 0.8rem;background:#0a1628;border:1px solid #1e293b;"
            "border-radius:4px;font-family:Space Mono,monospace;font-size:0.72rem;"
            "color:#334155;line-height:1.7;'>"
            "💡 Try: <b style='color:#475569'>RELIANCE · DLF · YESBANK · TATAMOTORS · HAL · INFY</b>"
            "</div>",
            unsafe_allow_html=True)

    if not run and not symbol:
        _show_landing()
        return

    if not symbol:
        st.warning("Please enter a stock symbol.")
        return

    # parse range
    rng_map = {"30–90%":(0.30,0.90),"30–50%":(0.30,0.50),
               "50–70%":(0.50,0.70),"70–90%":(0.70,0.90),"50–90%":(0.50,0.90)}
    lo, hi = rng_map.get(range_opt, (0.30, 0.90))

    with st.spinner(f"Fetching full history for **{symbol.upper()}** …"):
        data = analyze(symbol, lo, hi)

    if "error" in data:
        st.error(data["error"])
        return

    _render_results(data)


def _show_landing():
    st.markdown("""
    <div style='margin-top:3rem;text-align:center;'>
      <div style='font-family:Space Mono,monospace;font-size:1rem;
                  color:#1e3a5f;letter-spacing:0.12em;margin-bottom:2.5rem;'>
        ── HOW IT WORKS ──
      </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    for col, num, title, desc in [
        (c1,"01","ENTER SYMBOL","Type any NSE ticker — RELIANCE, TCS, ICICIBANK etc."),
        (c2,"02","AUTO FETCH","Pulls full price history (up to 25 years) from Yahoo Finance"),
        (c3,"03","DETECT FALLS","Finds every 30–90% crash from rolling 52-week highs"),
        (c4,"04","VERDICT","Tells you: cause · scope · origin · recovery est. · BUY/WAIT/AVOID"),
    ]:
        with col:
            st.markdown(f"""
            <div style='background:#0a1628;border:1px solid #1e293b;border-radius:6px;
                        padding:1.4rem 1.2rem;height:160px;'>
              <div style='font-family:Space Mono,monospace;font-size:1.6rem;
                          color:#1e3a5f;font-weight:700;'>{num}</div>
              <div style='font-family:Space Mono,monospace;font-size:0.78rem;
                          color:#3b82f6;font-weight:700;letter-spacing:0.06em;
                          margin:0.4rem 0 0.5rem;'>{title}</div>
              <div style='font-family:DM Sans,sans-serif;font-size:0.83rem;
                          color:#475569;line-height:1.5;'>{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div style='background:#0a1628;border:1px solid #1e293b;border-radius:6px;
                padding:1.2rem 1.5rem;'>
      <div style='font-family:Space Mono,monospace;font-size:0.72rem;
                  color:#1e3a5f;letter-spacing:0.1em;margin-bottom:0.8rem;'>
        CRASH EVENTS COVERED (1992 – 2026)
      </div>
      <div style='display:flex;flex-wrap:wrap;gap:8px;'>
    """, unsafe_allow_html=True)
    for ev in CRASH_EVENTS:
        st.markdown(
            f"<span style='background:#0f172a;border:1px solid #1e293b;"
            f"border-radius:3px;padding:3px 10px;font-family:Space Mono,monospace;"
            f"font-size:0.68rem;color:#475569;'>{ev['label']}</span>",
            unsafe_allow_html=True)
    st.markdown("</div></div>", unsafe_allow_html=True)


def _render_results(data: dict):
    dds = data["drawdowns"]
    sym = data["symbol"]
    sector = data["sector"]
    sec_info = SECTOR_RECOVERY.get(sector, SECTOR_RECOVERY["Unknown"])

    # ── TOP METRICS ───────────────────────────────────────────────────────────
    st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)

    m1, m2, m3, m4, m5, m6 = st.columns(6)
    cp   = data["current_price"]
    w52h = data["week52_high"]
    w52l = data["week52_low"]
    d52  = data["from_52w_high"]
    d52_col = "normal" if d52 >= -10 else "inverse"

    m1.metric("SYMBOL",       sym)
    m2.metric("SECTOR",       sector)
    m3.metric("CURRENT PRICE",f"₹ {cp:,.1f}")
    m4.metric("52W HIGH",     f"₹ {w52h:,.1f}")
    m5.metric("FROM 52W HIGH",f"{d52:+.1f}%", delta_color=d52_col)
    m6.metric("DRAWDOWNS FOUND", str(len(dds)),
              delta="in selected range", delta_color="off")

    st.markdown("<div style='height:0.4rem'></div>", unsafe_allow_html=True)

    # ── SECTOR RECOVERY BANNER ────────────────────────────────────────────────
    speed_colors = {"Fast":"#14532d","Moderate":"#451a03","Slow":"#450a0a","Gainer":"#0c0a45"}
    speed_text   = {"Fast":"#86efac","Moderate":"#fcd34d","Slow":"#fca5a5","Gainer":"#a5b4fc"}
    spd = sec_info["speed"]
    st.markdown(f"""
    <div style='background:{speed_colors.get(spd,"#1e293b")};border:1px solid #1e293b;
                border-radius:5px;padding:0.65rem 1.2rem;display:flex;
                align-items:center;gap:16px;margin-bottom:0.8rem;'>
      <span style='font-family:Space Mono,monospace;font-size:0.72rem;
                   color:#475569;letter-spacing:0.1em;'>SECTOR RECOVERY PROFILE</span>
      <span style='font-family:Space Mono,monospace;font-size:0.85rem;font-weight:700;
                   color:{speed_text.get(spd,"#e2e8f0")};'>
        {sec_info["emoji"]}  {sector}  ·  {spd} Recovery  ·  Typical: {sec_info["months"]} months
      </span>
      <span style='font-family:DM Sans,sans-serif;font-size:0.78rem;color:#475569;
                   margin-left:auto;'>{data["data_years"]} years of history analysed</span>
    </div>
    """, unsafe_allow_html=True)

    if not dds:
        st.info(f"No drawdowns of {data.get('range','30–90%')} found for **{sym}** in this date range.")
        return

    # ── SUMMARY TABLE ─────────────────────────────────────────────────────────
    with st.expander(f"📊  SUMMARY TABLE  —  {len(dds)} drawdown(s) found", expanded=False):
        rows = []
        for dd in reversed(dds):
            v = dd["verdict"]
            cls = dd["cls"]
            rows.append({
                "Peak Date":    str(dd["peak_date"])[:10],
                "Trough Date":  str(dd["trough_date"])[:10],
                "Peak ₹":       f"₹{dd['peak_price']:,.0f}",
                "Trough ₹":     f"₹{dd['trough_price']:,.0f}",
                "Fall %":       f"−{dd['drawdown_pct']}%",
                "Crash Event":  cls["crash_label"],
                "Scope":        cls["scope"],
                "Origin":       cls["origin"],
                "Recovered":    "Yes" if dd["recovered"] else "Open",
                "Rec. Months":  f"{dd['recovery_months']:.0f}" if dd["recovered"] else "—",
                "Verdict":      v["label"],
            })
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

    # ── DRAWDOWN CARDS ────────────────────────────────────────────────────────
    st.markdown(
        f"<div style='font-family:Space Mono,monospace;font-size:0.72rem;"
        f"color:#1e3a5f;letter-spacing:0.12em;margin:0.6rem 0 0.5rem;'>"
        f"── DETAILED DRAWDOWN HISTORY  (most recent first) ──</div>",
        unsafe_allow_html=True)

    for dd in reversed(dds):
        _draw_card(dd, sector)


def _draw_card(dd: dict, sector: str):
    v   = dd["verdict"]
    cls = dd["cls"]
    drop = dd["drawdown_pct"]

    bar_pct  = min(drop / 90 * 100, 100)
    bar_color = "#ef4444" if drop >= 70 else "#f59e0b" if drop >= 50 else "#fb923c"
    vcolor   = v["color"]

    peak_s   = str(dd["peak_date"])[:10]
    trough_s = str(dd["trough_date"])[:10]
    rec_s    = str(dd["recovery_date"])[:10] if dd["recovery_date"] else "Still open ▸"

    current_line = ""
    if not dd["recovered"] and dd.get("current_price"):
        cr = dd.get("current_recovery_pct", 0) or 0
        col = "#22c55e" if cr > 20 else "#f59e0b"
        current_line = (f"<span style='color:{col};font-size:0.8rem;'>"
                        f"  ·  Now: ₹{dd['current_price']:,.1f}  "
                        f"(+{cr:.0f}% from trough)</span>")

    rec_info = ""
    if dd["recovered"]:
        rec_info = (f"<span style='color:#22c55e;font-size:0.82rem;font-weight:600;'>"
                    f"  ✓  Recovered in {dd['recovery_months']:.0f} months</span>")

    reasons_html = ""
    for r in v.get("reasons", []):
        reasons_html += (f"<li style='font-family:DM Sans,sans-serif;font-size:0.78rem;"
                         f"color:#475569;margin:2px 0;'>{r}</li>")

    st.markdown(f"""
    <div style='background:#0a1628;border:1px solid #1e3a5f;border-radius:6px;
                padding:1.2rem 1.4rem;margin-bottom:0.8rem;'>

      <!-- header row -->
      <div style='display:flex;justify-content:space-between;align-items:center;
                  margin-bottom:0.5rem;'>
        <div style='font-family:Space Mono,monospace;font-size:0.8rem;color:#475569;'>
          {peak_s}  →  {trough_s}  →  {rec_s}
          {rec_info}
        </div>
        <div style='background:{bar_color};color:#000;font-family:Space Mono,monospace;
                    font-weight:700;font-size:1rem;padding:4px 14px;border-radius:4px;'>
          −{drop}%
        </div>
      </div>

      <!-- price row -->
      <div style='font-family:Space Mono,monospace;font-size:1rem;
                  color:#e2e8f0;margin-bottom:0.5rem;'>
        ₹{dd['peak_price']:,.1f}  <span style='color:#334155;'>→</span>
        ₹{dd['trough_price']:,.1f}
        {current_line}
      </div>

      <!-- progress bar -->
      <div style='background:#1e293b;border-radius:2px;height:5px;
                  margin-bottom:0.8rem;overflow:hidden;'>
        <div style='background:{bar_color};width:{bar_pct}%;height:5px;
                    border-radius:2px;'></div>
      </div>

      <!-- badges -->
      <div style='display:flex;flex-wrap:wrap;gap:6px;margin-bottom:0.7rem;'>
        <span style='background:#0f172a;border:1px solid #3b82f6;color:#60a5fa;
                     font-family:Space Mono,monospace;font-size:0.65rem;font-weight:700;
                     padding:3px 10px;border-radius:3px;letter-spacing:0.04em;'>
          {cls['crash_label']}
        </span>
        {scope_badge(cls['scope'])}
        {origin_badge(cls['origin'])}
      </div>

      <!-- cause -->
      <div style='font-family:DM Sans,sans-serif;font-size:0.83rem;color:#64748b;
                  border-left:2px solid #1e3a5f;padding-left:0.8rem;
                  margin-bottom:0.8rem;line-height:1.5;'>
        {cls['cause']}
      </div>

      <!-- verdict + timeline -->
      <div style='display:flex;align-items:center;gap:16px;flex-wrap:wrap;'>
        <span style='font-family:Space Mono,monospace;font-size:0.9rem;
                     font-weight:700;color:{vcolor};'>
          {v['label']}
        </span>
        <span style='font-family:DM Sans,sans-serif;font-size:0.8rem;color:#334155;'>
          Est. recovery window: <b style='color:#475569;'>{v['timeline']}</b>
        </span>
      </div>

      <!-- reasons -->
      {'<ul style="margin:0.5rem 0 0 1rem;padding:0;">' + reasons_html + '</ul>'
        if reasons_html else ''}

    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
#  RUN
# ══════════════════════════════════════════════════════════════════════════════

if not check_password():
    st.stop()

main()
