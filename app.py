import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import time
from datetime import datetime
from zoneinfo import ZoneInfo

st.set_page_config(layout="wide", page_title="RBS Scanner")

st.title("📈 Range-Bound Swing (RBS) Scanner")
st.write(
    "Finds stocks with a **20%+ sideways range**, at least **2 confirmed support "
    "and 2 confirmed resistance touches in zig-zag order**, currently sitting on the "
    "**3rd (or later) touch of support with a reversal forming**, and **both revenue "
    "and net profit improving YoY**."
)

# ---------------- VSpartans Stock Universe ----------------
V40 = [
    "BAJAJHLDNG.NS","ABBOTINDIA.NS","AXISBANK.NS","PFIZER.NS","BERGEPAINT.NS","TITAN.NS",
    "HINDUNILVR.NS","BATAINDIA.NS","LT.NS","RELIANCE.NS","MARICO.NS","BAJAJ-AUTO.NS",
    "KOTAKBANK.NS","TCS.NS","DABUR.NS","SBIN.NS","VOLTAS.NS","PGHH.NS","ITC.NS",
    "BAJFINANCE.NS","ICICIBANK.NS","HCLTECH.NS","HDFCBANK.NS","HDFCLIFE.NS","GILLETTE.NS",
    "HAVELLS.NS","COLPAL.NS","PIDILITIND.NS","MARUTI.NS","HDFCAMC.NS","NESTLEIND.NS",
    "ICICIPRULI.NS","ICICIGI.NS","ASIANPAINT.NS","GLAXO.NS","DMART.NS","PAGEIND.NS",
    "INFY.NS","BAJAJFINSV.NS"
]

V40_NEXT = [
    "CDSL.NS","BSE.NS","JIOFIN.NS","ANGELONE.NS","CAMS.NS","MCX.NS","ULTRACEMCO.NS","ACC.NS",
    "TEAMLEASE.NS","ASTRAZEN.NS","CIPLA.NS","ERIS.NS","LALPATHLAB.NS","APOLLOHOSP.NS",
    "MEDANTA.NS","FORTIS.NS","ADANIPORTS.NS","JSWINFRA.NS","AWL.NS","GODREJCP.NS","DIXON.NS",
    "KAJARIACER.NS","HONAUT.NS","DMART.NS","RELAXO.NS","BLUESTARCO.NS","BOSCHLTD.NS",
    "EICHERMOT.NS","MRF.NS","M&M.NS","TATAMOTORS.NS","HYUNDAI.NS","INDHOTEL.NS","ITCHOTELS.NS",
    "UNITDSPR.NS","RADICO.NS","UBL.NS","VBL.NS"
]

V200 = [
    "LTM.NS",
    "PGHH.NS","WAAREEINDO.NS","TIPSMUSIC.NS","ICICIAMC.NS","COLPAL.NS","GILLETTE.NS","SANOFICONR.NS",
    "WAAREERTL.NS","NESTLEIND.NS","PGHL.NS","GVPIL.NS","GVT&D.NS","MCX.NS","IGIL.NS",
    "ENRIN.NS","ESABINDIA.NS","PAGEIND.NS","JPOLYINVST.NS","WEBELSOLAR.NS","TCS.NS","GLAXO.NS",
    "TENNIND.NS","CASTROLIND.NS","BSE.NS","HBLENGINE.NS","SANOFI.NS","ANANDRATHI.NS","INGERRAND.NS",
    "CRIZAC.NS","IEX.NS","3MINDIA.NS","CAMS.NS","MARICO.NS","IRCTC.NS","OFSS.NS",
    "ATLANTAELE.NS","EMMVEE.NS","ABBOTINDIA.NS","NAM-INDIA.NS","GRSE.NS","HDFCAMC.NS","HINDCOPPER.NS",
    "TRAVELFOOD.NS","DIXON.NS","GKENERGY.NS","CRAMC.NS","INFY.NS","GLENMARK.NS","NATIONALUM.NS",
    "CUMMINSIND.NS","ITC.NS","MSUMI.NS","WAAREEENER.NS","HYUNDAI.NS","OSWALPUMPS.NS","SOLARINDS.NS",
    "PRUDENT.NS","GROWW.NS","BEL.NS","FORCEMOT.NS","MAZDOCK.NS","SHARDAMOTR.NS","TRITURBINE.NS",
    "HEROMOTOCO.NS","SUZLON.NS","COALINDIA.NS","CHENNPETRO.NS","ECLERX.NS","AJANTPHARM.NS","PERSISTENT.NS",
    "TDPOWERSYS.NS","INOXINDIA.NS","POLYCAB.NS","BBTC.NS","CRISIL.NS","LGEINDIA.NS","ABSLAMC.NS",
    "CDSL.NS","HAL.NS","ACE.NS","APLAPOLLO.NS","ACUTAAS.NS","APARINDS.NS","PIDILITIND.NS",
    "DDEVPLSTIK.NS","NBCC.NS","ENGINERSIN.NS","VIKRAMSOLR.NS","EICHERMOT.NS","HCLTECH.NS","ANTHEM.NS",
    "KIRLPNU.NS","MSTCLTD.NS","GODFRYPHLP.NS","SHARDACROP.NS","HEXT.NS","TATAELXSI.NS","ABB.NS",
    "SKFINDIA.NS","LTIM.NS","POWERINDIA.NS","FIEMIND.NS","BLS.NS","KFINTECH.NS","BAYERCROP.NS",
    "JYOTHYLAB.NS","CPPLUS.NS","HINDUNILVR.NS","RUBICON.NS","VSTIND.NS","RRKABEL.NS","EMAMILTD.NS",
    "GPPL.NS","INDIAMART.NS","LALPATHLAB.NS","STYL.NS","SCHAEFFLER.NS","NMDC.NS","JAMNAAUTO.NS",
    "CGPOWER.NS","LTTS.NS","ASHOKA.NS","BLUEJET.NS","NEULANDLAB.NS","UNITDSPR.NS","ASIANPAINT.NS",
    "TANLA.NS","KPITTECH.NS","GABRIEL.NS","CHAMBLFERT.NS","SUPRIYA.NS","NEWGEN.NS","HAVELLS.NS",
    "KSB.NS","CAPLIPOINT.NS","AVANTIFEED.NS","DOMS.NS","RADICO.NS","PFIZER.NS","QUESS.NS",
    "AJAXENGG.NS","ALIVUS.NS","DHANUKA.NS","MANYAVAR.NS","VOLTAMP.NS","COFORGE.NS","SUMICHEM.NS",
    "KAJARIACER.NS","NSDL.BO","TECHM.NS","RAILTEL.NS","ZENSARTECH.NS","PETRONET.NS","JSWDULUX.NS",
    "BALUFORGE.NS","REFEX.NS","MISHTANN.BO","HSCL.NS","MPHASIS.NS","ELGIEQUIP.NS","COROMANDEL.NS",
    "RITES.NS","BIKAJI.NS","DIVISLAB.NS","DATAPATTNS.NS","ICICIGI.NS","BERGEPAINT.NS","BOSCHLTD.NS",
    "FINEORG.NS","SIEMENS.NS","VESUVIUS.NS","VINATIORGA.NS","WABAG.NS","BLUESTARCO.NS","ALKEM.NS",
    "GRINDWELL.NS","BSOFT.NS","LOTUSDEV.NS","AIAENG.NS","TATATECH.NS","ELECON.NS","SUPREMEIND.NS",
    "EIHOTEL.NS","CLEAN.NS","NIITMTS.NS","SUNPHARMA.NS","AHLUCONT.NS","GPIL.NS","KIRLOSBROS.NS",
    "DABUR.NS","KEI.NS",
]

def dedupe(tickers):
    seen = set()
    out = []
    for t in tickers:
        if t not in seen:
            seen.add(t)
            out.append(t)
    return out

V40 = dedupe(V40)
V40_NEXT = dedupe(V40_NEXT)
V200 = dedupe(V200)

st.caption(
    "NPA (bad-loan) trend is part of Vivek sir's fundamental filter for banks/NBFCs but isn't "
    "available through this data source — verify that manually on Screener.in for financial stocks."
)

option = st.selectbox("Select Stock Universe to Scan:", ["V40", "V40 Next", "V200", "Custom Tickers"])

if option == "V40":
    tickers = V40
elif option == "V40 Next":
    tickers = V40_NEXT
elif option == "V200":
    tickers = V200
else:
    symbols_input = st.text_input(
        "Enter Custom Tickers (comma separated)",
        "RELIANCE.NS, TCS.NS, INFY.NS, HDFCBANK.NS, TATAMOTORS.NS"
    )
    tickers = [s.strip() for s in symbols_input.split(",") if s.strip()]

st.info(f"Loaded {len(tickers)} stocks for scanning.")

with st.sidebar:
    st.header("Tuning")
    pivot_window = st.slider("Pivot sensitivity (trading days)", 3, 10, 5,
                              help="A local high/low must be the extreme point within this many days on either side to count as a pivot.")
    level_tolerance = st.slider("Level clustering tolerance (%)", 1.0, 5.0, 3.0, step=0.5,
                                 help="How close two pivots must be (as % of price) to count as touching the same support/resistance level.") / 100
    min_gap_days = st.slider("Minimum days between touches", 3, 15, 5,
                              help="Two pivots closer together than this are treated as one visit to the level, not two separate touches.")

# ---------------- Core RBS logic ----------------

def find_pivots(df, window):
    """Local extrema: a bar is a pivot high/low if it's the max/min within +/- window days."""
    highs = df['High'].values
    lows = df['Low'].values
    n = len(df)
    piv_high_idx, piv_low_idx = [], []
    for i in range(window, n - window):
        seg_h = highs[i-window:i+window+1]
        seg_l = lows[i-window:i+window+1]
        if highs[i] == seg_h.max():
            piv_high_idx.append(i)
        if lows[i] == seg_l.min():
            piv_low_idx.append(i)
    return piv_high_idx, piv_low_idx

def cluster_levels(idx_list, price_lookup, tolerance):
    """Group pivot indices into price levels within `tolerance` of each other."""
    if not idx_list:
        return []
    points = sorted([(i, price_lookup[i]) for i in idx_list], key=lambda x: x[1])
    clusters, current = [], [points[0]]
    for p in points[1:]:
        if abs(p[1] - current[-1][1]) / current[-1][1] <= tolerance:
            current.append(p)
        else:
            clusters.append(current)
            current = [p]
    clusters.append(current)
    levels = []
    for c in clusters:
        avg_price = sum(x[1] for x in c) / len(c)
        idxs = sorted(x[0] for x in c)
        levels.append({"price": avg_price, "touch_idx": idxs})
    return levels

def distinct_touch_count(idxs, min_gap_days):
    """Collapse pivots that are close in time into a single touch event."""
    if not idxs:
        return 0, []
    idxs = sorted(idxs)
    kept = [idxs[0]]
    for i in idxs[1:]:
        if i - kept[-1] >= min_gap_days:
            kept.append(i)
    return len(kept), kept

def check_zigzag(support_touches, resistance_touches):
    """Merge support+resistance touch dates chronologically, collapse consecutive
    same-side touches, and confirm an alternating S/R/S/R pattern with >=2 of each."""
    events = [(i, 'S') for i in support_touches] + [(i, 'R') for i in resistance_touches]
    events.sort(key=lambda x: x[0])
    collapsed = []
    for i, side in events:
        if not collapsed or collapsed[-1][1] != side:
            collapsed.append((i, side))
    s_count = sum(1 for _, side in collapsed if side == 'S')
    r_count = sum(1 for _, side in collapsed if side == 'R')
    return s_count >= 2 and r_count >= 2, s_count, r_count

def reversal_confirmed(df):
    """Simple higher-high / higher-low check over the last 3 bars near support."""
    if len(df) < 3:
        return False
    last3 = df.iloc[-3:]
    highs = last3['High'].values
    lows = last3['Low'].values
    return highs[-1] > highs[-2] and lows[-1] > lows[-2]

def fundamentals_status(stock):
    """Returns (status, revenue_yoy_str, profit_yoy_str).
    status: 'pass' (both YoY > 0), 'fail' (a verified number is <= 0), 'unverified' (data missing).
    YoY = latest quarter vs the SAME quarter last year (column 0 vs column 4)."""
    try:
        fin = stock.quarterly_financials
    except Exception:
        return "unverified", "N/A", "N/A"
    if fin is None or fin.empty or fin.shape[1] < 5:
        return "unverified", "N/A", "N/A"

    def pick(exact, contains):
        if exact in fin.index:
            return exact
        c = [i for i in fin.index if contains in i]
        return c[0] if c else None

    rev_row = pick("Total Revenue", "Revenue")
    pro_row = pick("Net Income", "Net Income")

    def yoy(row):
        if row is None:
            return None
        now, prev = fin.loc[row].iloc[0], fin.loc[row].iloc[4]
        if pd.notna(now) and pd.notna(prev) and prev > 0:
            return (now - prev) / prev * 100
        return None

    s_val, p_val = yoy(rev_row), yoy(pro_row)
    s_str = f"{s_val:.1f}%" if s_val is not None else "N/A"
    p_str = f"{p_val:.1f}%" if p_val is not None else "N/A"
    if s_val is None or p_val is None:
        return "unverified", s_str, p_str
    return ("pass" if (s_val > 0 and p_val > 0) else "fail"), s_str, p_str


_now_ist = datetime.now(ZoneInfo("Asia/Kolkata"))
_market_open = _now_ist.weekday() < 5 and (9, 15) <= (_now_ist.hour, _now_ist.minute) < (15, 30)
if _market_open:
    st.warning(
        f"⏰ Market is open right now ({_now_ist.strftime('%H:%M')} IST). Today's candle is unfinished, "
        "so the reversal check can mislead. Best to scan after 3:30 PM, or keep the box below ticked "
        "to use the last COMPLETED candle."
    )

with st.sidebar:
    drop_partial = st.checkbox(
        "Ignore today's unfinished candle",
        value=_market_open,
        help="When ticked, the scan drops today's candle if it is still forming and uses the last "
             "completed day. Auto-ticked while the market is open."
    )
    fund_mode = st.radio(
        "Fundamentals gate",
        ["Strict (must pass)", "Show unverified too", "Off"],
        index=1,
        help="yfinance often has missing quarterly data for Indian stocks. 'Show unverified too' keeps "
             "those stocks but marks them so you can check Screener.in yourself. Only a verified "
             "decline removes a stock."
    )

if st.button("Run RBS Scan"):
    results, watch, errors, no_data = [], [], [], []
    funnel = {
        "1. Tickers loaded": len(tickers),
        "2. Price data received": 0,
        "3. Valid 20%+ zig-zag range": 0,
        "4. Sitting at support (3rd+ touch)": 0,
        "5. Reversal bar present": 0,
        "6. Fundamentals pass the gate": 0,
    }
    progress = st.progress(0, text="Starting scan...")

    for n_done, symbol in enumerate(tickers, start=1):
        progress.progress(n_done / len(tickers), text=f"Scanning {symbol}...")
        try:
            stock = yf.Ticker(symbol)
            df = stock.history(period="1y")
            if drop_partial and not df.empty and df.index[-1].date() == datetime.now(ZoneInfo("Asia/Kolkata")).date():
                df = df.iloc[:-1]
            if df.empty or len(df) < 100:
                no_data.append(symbol)
                continue
            funnel["2. Price data received"] += 1

            close_lookup = df['Close'].values
            high_lookup = df['High'].values
            low_lookup = df['Low'].values
            current_price = close_lookup[-1]

            piv_high_idx, piv_low_idx = find_pivots(df, pivot_window)
            support_levels = cluster_levels(piv_low_idx, low_lookup, level_tolerance)
            resistance_levels = cluster_levels(piv_high_idx, high_lookup, level_tolerance)

            best_candidate = None
            for s in support_levels:
                for r in resistance_levels:
                    if r["price"] <= s["price"]:
                        continue
                    range_width = ((r["price"] - s["price"]) / s["price"]) * 100
                    if range_width < 20.0:
                        continue
                    s_touches_n, s_touches_idx = distinct_touch_count(s["touch_idx"], min_gap_days)
                    r_touches_n, r_touches_idx = distinct_touch_count(r["touch_idx"], min_gap_days)
                    if s_touches_n < 2 or r_touches_n < 2:
                        continue
                    is_zigzag, s_cnt, r_cnt = check_zigzag(s_touches_idx, r_touches_idx)
                    if not is_zigzag:
                        continue
                    if best_candidate is None or range_width > best_candidate["range_width"]:
                        best_candidate = {
                            "support": s["price"], "resistance": r["price"],
                            "range_width": range_width,
                            "support_touches": s_cnt, "resistance_touches": r_cnt
                        }

            if best_candidate is None:
                continue
            funnel["3. Valid 20%+ zig-zag range"] += 1

            near_support = (
                best_candidate["support"] * (1 - level_tolerance) <= current_price
                <= best_candidate["support"] * (1 + level_tolerance)
            )
            if not (near_support and best_candidate["support_touches"] >= 2):
                continue
            funnel["4. Sitting at support (3rd+ touch)"] += 1

            upside = ((best_candidate["resistance"] - current_price) / current_price) * 100

            if not reversal_confirmed(df):
                # At support but no turn yet: keep as a watch-list name for the coming days
                watch.append({
                    "Symbol": symbol,
                    "Current Price": f"₹{current_price:.2f}",
                    "Support": round(best_candidate["support"], 2),
                    "Resistance": round(best_candidate["resistance"], 2),
                    "Range Width": f"{best_candidate['range_width']:.1f}%",
                    "Upside to Resistance": f"{upside:.1f}%",
                })
                continue
            funnel["5. Reversal bar present"] += 1

            status, sales_growth, profit_growth = fundamentals_status(stock)
            if fund_mode.startswith("Strict") and status != "pass":
                continue
            if fund_mode.startswith("Show") and status == "fail":
                continue
            funnel["6. Fundamentals pass the gate"] += 1

            results.append({
                "Symbol": symbol,
                "Current Price": f"₹{current_price:.2f}",
                "Support Level": round(best_candidate["support"], 2),
                "Resistance Level": round(best_candidate["resistance"], 2),
                "Range Width": f"{best_candidate['range_width']:.1f}%",
                "Support Touches": best_candidate["support_touches"],
                "Resistance Touches": best_candidate["resistance_touches"],
                "Fundamentals": {"pass": "✅ verified", "unverified": "⚠️ verify on Screener.in",
                                 "fail": "❌"}.get(status, "—") if not fund_mode == "Off" else "not checked",
                "YoY Revenue Growth": sales_growth,
                "YoY Net Profit Growth": profit_growth,
                "Target Upside": f"{upside:.1f}%",
            })
        except Exception as e:
            errors.append(f"{symbol}: {type(e).__name__}: {str(e)[:90]}")
            continue
        finally:
            time.sleep(0.1)  # gentle on yfinance, avoids rate-limit blanks

    progress.empty()

    if drop_partial and _market_open:
        st.caption("Scan used the last COMPLETED candle; today's unfinished candle was ignored.")
    st.subheader("Scan funnel — where stocks drop out")
    st.dataframe(
        pd.DataFrame({"Stage": list(funnel.keys()), "Stocks remaining": list(funnel.values())}),
        use_container_width=True, hide_index=True,
    )
    if no_data:
        with st.expander(f"No price data for {len(no_data)} tickers (check symbol or rate limit)"):
            st.write(", ".join(no_data))
    if errors:
        with st.expander(f"{len(errors)} errors during scan"):
            st.write("\n".join(errors[:30]))

    if results:
        st.success(f"Found {len(results)} stock(s) matching RBS.")
        st.dataframe(pd.DataFrame(results), use_container_width=True)
    else:
        st.info("No full RBS match today. Check the funnel above to see which stage is removing stocks.")

    if watch:
        st.subheader("👀 Watch list — at support, waiting for the reversal bar")
        st.dataframe(pd.DataFrame(watch), use_container_width=True)

