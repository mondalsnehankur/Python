"""City Pulse: a personal weather decision system.

Milestone 2: decision engine and dashboard.

Install:  pip install streamlit pandas
Run:      streamlit run city_pulse.py
Test:     python -m unittest -v
Data:     Open-Meteo (https://open-meteo.com), no API key for non-commercial use.
"""
import html
import json
import sqlite3
from contextlib import closing
from datetime import datetime, timedelta, timezone
from urllib.parse import urlencode
from urllib.request import urlopen

import pandas as pd
import streamlit as st

DB_FILE = "city_pulse_v2.db"
GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
AIR_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

# name, ideal feels-like °C, weights for temperature, rain, wind, air
DEFAULT_ACTIVITIES = [
    ("Running", 18, 0.35, 0.25, 0.10, 0.30),
    ("Walking", 23, 0.35, 0.30, 0.10, 0.25),
    ("Cycling", 21, 0.30, 0.30, 0.20, 0.20),
    ("Drying clothes", 32, 0.25, 0.55, 0.20, 0.00),
]
FACTOR_NAMES = {"temp": "temperature", "rain": "rain risk", "wind": "wind", "air": "air quality"}


# ================ Data access ================
@st.cache_data(ttl=600, show_spinner=False)
def fetch_json(url, **params):
    with urlopen(f"{url}?{urlencode(params)}", timeout=15) as response:
        return json.load(response)


def find_places(name):
    return fetch_json(GEO_URL, name=name, count=5).get("results", [])


def get_hours(lat, lon):
    """Return (hourly DataFrame, local time now, air quality available?)."""
    weather = fetch_json(
        WEATHER_URL, latitude=lat, longitude=lon, timezone="auto", forecast_days=3,
        hourly="apparent_temperature,precipitation_probability,precipitation,"
               "weather_code,wind_speed_10m,is_day")
    hours = pd.DataFrame(weather["hourly"])
    hours["time"] = pd.to_datetime(hours["time"])
    air_ok = True
    try:
        air = pd.DataFrame(fetch_json(
            AIR_URL, latitude=lat, longitude=lon, timezone="auto",
            forecast_days=3, hourly="us_aqi")["hourly"])
        air["time"] = pd.to_datetime(air["time"])
        hours = hours.merge(air, on="time", how="left")
    except (OSError, ValueError, KeyError):
        hours["us_aqi"] = None
        air_ok = False
    now = (datetime.now(timezone.utc).replace(tzinfo=None)
           + timedelta(seconds=weather["utc_offset_seconds"]))
    return hours, now, air_ok


# ================ Database ================
SCHEMA = """
CREATE TABLE IF NOT EXISTS places (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE,
    latitude REAL NOT NULL, longitude REAL NOT NULL);
CREATE TABLE IF NOT EXISTS activities (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE, ideal_temp REAL NOT NULL,
    weight_temp REAL, weight_rain REAL, weight_wind REAL, weight_air REAL);
CREATE TABLE IF NOT EXISTS forecast_errors (
    place_id INTEGER REFERENCES places(id), valid_time TEXT, days_ahead INTEGER,
    variable TEXT, predicted REAL, reference REAL,
    PRIMARY KEY (place_id, valid_time, days_ahead, variable));
CREATE TABLE IF NOT EXISTS decisions (
    id INTEGER PRIMARY KEY, place_id INTEGER NOT NULL REFERENCES places(id),
    activity_id INTEGER NOT NULL REFERENCES activities(id), created TEXT NOT NULL,
    start_time TEXT NOT NULL, duration INTEGER NOT NULL, score REAL NOT NULL,
    confidence REAL, reasons TEXT);
CREATE TABLE IF NOT EXISTS ratings (
    id INTEGER PRIMARY KEY, decision_id INTEGER NOT NULL REFERENCES decisions(id),
    thermal_feel INTEGER CHECK (thermal_feel BETWEEN -2 AND 2),
    enjoyment INTEGER CHECK (enjoyment BETWEEN 1 AND 5),
    is_sample INTEGER NOT NULL DEFAULT 0);
"""


def connect():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    with closing(connect()) as conn, conn:
        conn.executescript(SCHEMA)
        conn.executemany(
            """INSERT OR IGNORE INTO activities (name, ideal_temp, weight_temp,
               weight_rain, weight_wind, weight_air) VALUES (?,?,?,?,?,?)""",
            DEFAULT_ACTIVITIES)


def read_df(sql, params=()):
    with closing(connect()) as conn:
        return pd.read_sql_query(sql, conn, params=params)


def get_activity(name):
    return read_df("SELECT * FROM activities WHERE name=?", (name,)).iloc[0].to_dict()


def save_decision(place, activity_id, created, window, duration):
    with closing(connect()) as conn, conn:
        conn.execute("INSERT OR IGNORE INTO places (name, latitude, longitude) VALUES (?,?,?)",
                     (place["name"], place["latitude"], place["longitude"]))
        place_id = conn.execute("SELECT id FROM places WHERE name=?",
                                (place["name"],)).fetchone()[0]
        conn.execute(
            """INSERT INTO decisions (place_id, activity_id, created, start_time,
               duration, score, reasons) VALUES (?,?,?,?,?,?,?)""",
            (place_id, int(activity_id), created.isoformat(" ", "seconds"),
             window["start"].isoformat(" ", "minutes"), duration, window["score"],
             "; ".join(window["reasons"])))


# ================ Decision engine ================
def clamp(value):
    return float(min(max(value, 0), 100))


def factor_scores(row, activity):
    """Score each factor from 0 to 100. A missing value gives None."""
    drying = activity["name"] == "Drying clothes"
    scores = dict.fromkeys(FACTOR_NAMES)
    feels = row.get("apparent_temperature")
    if pd.notna(feels):
        gap = feels - activity["ideal_temp"]
        if drying:  # warmer than ideal does no harm to laundry
            gap = min(gap, 0)
        scores["temp"] = clamp(100 - 6 * abs(gap))
    chance, amount = row.get("precipitation_probability"), row.get("precipitation")
    rain = []
    if pd.notna(chance):
        rain.append(100 - chance)
    if pd.notna(amount):
        rain.append(100 - 40 * amount)
    if rain:
        scores["rain"] = clamp(min(rain))
    wind = row.get("wind_speed_10m")
    if pd.notna(wind):
        scores["wind"] = clamp(40 + 3 * wind) if drying else clamp(100 - 4 * max(wind - 10, 0))
    aqi = row.get("us_aqi")
    if pd.notna(aqi):
        scores["air"] = clamp(100 - max(aqi - 50, 0) / 1.5)
    return scores


def score_hour(row, activity):
    """Return (total score or None, factor scores, safety note or None)."""
    factors = factor_scores(row, activity)
    if factors["temp"] is None or factors["rain"] is None:
        return None, factors, "Missing temperature or rain data"
    used = {k: v for k, v in factors.items()
            if v is not None and activity[f"weight_{k}"] > 0}
    total_weight = sum(activity[f"weight_{k}"] for k in used)
    total = sum(v * activity[f"weight_{k}"] for k, v in used.items()) / total_weight

    note = None
    code, aqi = row.get("weather_code"), row.get("us_aqi")
    if pd.notna(code) and code >= 95:
        total, note = min(total, 10), "Thunderstorm"
    elif activity["weight_air"] > 0 and pd.notna(aqi) and aqi > 200:
        total, note = min(total, 30), "Very poor air"
    elif activity["weight_air"] > 0 and pd.notna(aqi) and aqi > 150:
        total, note = min(total, 50), "Unhealthy air"
    elif activity["weight_air"] > 0 and pd.notna(aqi) and aqi > 100:
        total, note = min(total, 69), "Air unhealthy for sensitive groups"
    if activity["name"] == "Drying clothes" and row.get("is_day") == 0:
        total, note = min(total, 20), "No daylight"
    return total, factors, note


def score_hours(hours, activity):
    results = [score_hour(row, activity) for row in hours.to_dict("records")]
    scored = hours.copy()
    scored["score"] = [total for total, _, _ in results]
    scored["note"] = [note for _, _, note in results]
    for key in FACTOR_NAMES:
        scored[key] = [factors[key] for _, factors, _ in results]
    return scored


def verdict(score):
    return "GO" if score >= 70 else "CAUTION" if score >= 45 else "SKIP"


def explain(block, activity):
    reasons = []
    for key, label in FACTOR_NAMES.items():
        if activity[f"weight_{key}"] == 0:
            continue
        values = block[key].dropna()
        if values.empty:
            reasons.append(f"? no data for {label}")
        elif values.mean() >= 75:
            reasons.append(f"+ good {label}" if key != "rain" else "+ low rain risk")
        elif values.mean() < 50:
            reasons.append(f"- poor {label}" if key != "rain" else "- high rain risk")
        else:
            reasons.append(f"~ fair {label}" if key != "rain" else "~ some rain risk")
    reasons += [f"! {note}" for note in block["note"].dropna().unique()]
    return reasons


def best_window(scored, activity, now, duration, first_hour, last_hour):
    """Best run of consecutive hours in the next 24, inside the free time.

    first_hour is included and last_hour is the time you must finish by.
    Thunderstorm and unscored hours are never recommended.
    """
    upcoming = scored[(scored["time"] > now) & (scored["time"] <= now + timedelta(hours=24))]
    upcoming = upcoming[(upcoming["time"].dt.hour >= first_hour)
                        & (upcoming["time"].dt.hour < last_hour)]
    best = None
    for i in range(len(upcoming) - duration + 1):
        block = upcoming.iloc[i:i + duration]
        span = block["time"].iloc[-1] - block["time"].iloc[0]
        if span != timedelta(hours=duration - 1):
            continue  # the hours are not consecutive
        if block["score"].isna().any() or (block["note"] == "Thunderstorm").any():
            continue
        score = float(block["score"].mean())
        if best is None or score > best["score"]:
            best = {"start": block["time"].iloc[0], "score": score,
                    "reasons": explain(block, activity)}
    return best


# ================ Design ================
THEMES = {
    "day": {"page": "#f6f1e7", "card": "#fffdf8", "text": "#1f2340", "muted": "#6b6f85",
            "line": "#e7dfcf", "accent": "#5b4bdb"},
    "night": {"page": "#0e1030", "card": "#191c45", "text": "#f2f1ff", "muted": "#a5a8cc",
              "line": "#2c3066", "accent": "#9d8cff"},
}
COLOURS = {"GO": "#168a5b", "CAUTION": "#b86e00", "SKIP": "#c0374a", "NONE": "#6b6f85"}
HEADLINES = {"GO": "Good to go", "CAUTION": "Go with care", "SKIP": "Better to skip"}
CARDS = [("temp", "Feels like", "apparent_temperature", "{:.0f} °C"),
         ("rain", "Chance of rain", "precipitation_probability", "{:.0f}%"),
         ("wind", "Wind", "wind_speed_10m", "{:.0f} km/h"),
         ("air", "Air quality (US AQI)", "us_aqi", "{:.0f}")]
DASHBOARD_HEIGHT = 650


def page_css(theme):
    t = THEMES[theme]
    return f"""<style>
.stApp {{background:{t['page']}; color:{t['text']}}}
header[data-testid="stHeader"] {{background:transparent}}
.block-container {{padding-top:2.5rem; max-width:1100px}}
.stApp [data-testid="stMain"] :is(h1,h2,h3,p,label), button[data-baseweb="tab"] p {{color:{t['text']}}}
.stApp [data-testid="stMain"] button[kind="secondary"] {{background:{t['accent']};
    border:0; border-radius:999px; padding:.5rem 1.4rem}}
.stApp [data-testid="stMain"] button[kind="secondary"] p {{color:#fff}}
</style>"""


def pulse_svg(upcoming, window, duration, accent, muted):
    """The next 24 hourly scores as one line, with the best window shaded."""
    width, left, top, height = 1000, 34, 12, 140
    step = (width - left - 10) / max(len(upcoming) - 1, 1)

    def y(score):
        return top + height * (1 - score / 100)

    parts, labels, segment = [], [], []
    for i, row in enumerate(upcoming.to_dict("records")):
        x = left + i * step
        if window and window["start"] <= row["time"] < window["start"] + timedelta(hours=duration):
            parts.append(f'<rect x="{x - step / 2:.1f}" y="{top}" width="{step:.1f}" '
                         f'height="{height}" fill="{accent}" opacity=".18"/>')
        if i % 3 == 0:
            labels.append(f'<text x="{x:.1f}" y="{top + height + 20}" text-anchor="middle">'
                          f'{row["time"]:%H:%M}</text>')
        if pd.isna(row["score"]):
            segment = []
            continue
        segment.append(f"{x:.1f},{y(row['score']):.1f}")
        parts.append(f'<circle cx="{x:.1f}" cy="{y(row["score"]):.1f}" r="3.5" fill="{accent}">'
                     f'<title>{row["time"]:%a %H:%M}: {row["score"]:.0f}/100</title></circle>')
        if len(segment) > 1:
            parts.append(f'<polyline points="{segment[-2]} {segment[-1]}" fill="none" '
                         f'stroke="{accent}" stroke-width="3" stroke-linecap="round"/>')
    guides = "".join(
        f'<line x1="{left}" x2="{width - 10}" y1="{y(v)}" y2="{y(v)}" stroke="{muted}" '
        f'stroke-dasharray="3 6" opacity=".5"/><text x="0" y="{y(v) + 4}">{v}</text>'
        for v in (45, 70))
    return (f'<svg viewBox="0 0 {width} 180" width="100%" fill="{muted}" font-size="12">'
            f'{guides}{"".join(parts)}{"".join(labels)}</svg>')


def dashboard_html(city, activity, scored, window, now, duration, theme):
    t = THEMES[theme]
    upcoming = scored[(scored["time"] > now) & (scored["time"] <= now + timedelta(hours=24))]
    if window:
        label = verdict(window["score"])
        end = window["start"] + timedelta(hours=duration)
        block = upcoming[(upcoming["time"] >= window["start"]) & (upcoming["time"] < end)]
        score, headline = round(window["score"]), HEADLINES[label]
        when = f"Best time: {window['start']:%a %H:%M} to {end:%H:%M}"
        notes = list(block["note"].dropna().unique())
    else:
        label, block, score, headline = "NONE", upcoming.iloc[:0], 0, "No suitable window"
        when, notes = "Try a shorter duration or more free time.", []

    cards = ""
    for key, title, column, fmt in CARDS:
        value, rating = block[column].astype(float).mean(), block[key].astype(float).mean()
        shown = "–" if pd.isna(value) else fmt.format(value)
        if activity[f"weight_{key}"] == 0:
            word, colour, fill = "Not used", COLOURS["NONE"], 0
        elif pd.isna(rating):
            word, colour, fill = "No data", COLOURS["NONE"], 0
        else:
            word, colour = (("Good", COLOURS["GO"]) if rating >= 75 else
                            ("Poor", COLOURS["SKIP"]) if rating < 50 else
                            ("Fair", COLOURS["CAUTION"]))
            fill = rating
        cards += (f'<div class="card"><small>{title}</small><div class="value">{shown}</div>'
                  f'<div class="bar"><i style="width:{fill:.0f}%;background:{colour}"></i></div>'
                  f'<b style="color:{colour}">{word}</b></div>')

    chips = "".join(f'<span class="chip">⚠ {html.escape(n)}</span>' for n in notes)
    shown_score = score if window else "–"
    return f"""<!doctype html><meta charset="utf-8"><style>
body{{margin:0;font-family:'Segoe UI',system-ui,sans-serif;background:{t['page']};color:{t['text']}}}
.top{{display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-bottom:14px}}
.brand{{font-size:28px;font-weight:800;letter-spacing:-1px}} .brand span{{color:{t['accent']}}}
small,.muted{{color:{t['muted']};font-size:13px}}
.hero{{display:flex;align-items:center;gap:28px;padding:24px 30px;border-radius:22px;color:#fff;
 background:linear-gradient(120deg,{COLOURS[label]},#26215c)}}
.ring{{width:124px;height:124px;border-radius:50%;flex:none;display:grid;place-items:center;
 background:conic-gradient(#fff {score}%,#ffffff33 0);animation:beat 2.4s ease-in-out infinite}}
.ring div{{width:100px;height:100px;border-radius:50%;background:#26215c;display:grid;
 place-items:center;font-size:38px;font-weight:800}}
.hero h1{{margin:0;font-size:36px}} .hero p{{margin:6px 0 0;font-size:17px}}
.chip{{display:inline-block;margin-top:10px;margin-right:8px;padding:4px 12px;border-radius:99px;
 background:#fff;color:#a12a3c;font-size:13px;font-weight:700}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin:14px 0}}
.card,.panel{{background:{t['card']};border:1px solid {t['line']};border-radius:18px;padding:15px 18px}}
.value{{font-size:30px;font-weight:700;margin:4px 0 8px}}
.bar{{height:6px;border-radius:9px;background:{t['line']};margin-bottom:8px;overflow:hidden}}
.bar i{{display:block;height:100%}}
@keyframes beat{{8%{{transform:scale(1.05)}}16%{{transform:scale(1)}}24%{{transform:scale(1.03)}}32%{{transform:scale(1)}}}}
</style>
<div class="top"><div class="brand">City<span>Pulse</span></div>
 <div class="muted">{html.escape(city)} · {now:%a %d %b, %H:%M}</div></div>
<div class="hero"><div class="ring"><div>{shown_score}</div></div>
 <div><small style="color:#ffffffcc">{html.escape(activity['name'])} · {duration} h</small>
  <h1>{headline}</h1><p>{when}</p>{chips}</div></div>
<div class="grid">{cards}</div>
<div class="panel"><b>Your next 24 hours</b>
 <div class="muted">Shaded: recommended window · above 70 is GO, below 45 is SKIP</div>
 {pulse_svg(upcoming, window, duration, t['accent'], t['muted'])}</div>"""


def show_html(markup, height):
    if hasattr(st, "iframe"):  # newer Streamlit
        st.iframe(markup, height=height)
    else:
        import streamlit.components.v1 as components
        components.html(markup, height=height, scrolling=True)


# ================ Interface ================
def choose_place():
    name = st.sidebar.text_input("City", "Delhi", max_chars=80).strip()
    if not name:
        return None
    matches = find_places(name)
    if not matches:
        st.sidebar.warning("City not found. Check the spelling.")
        return None
    labels = [", ".join(filter(None, (m["name"], m.get("admin1"), m.get("country"))))
              for m in matches]
    index = st.sidebar.selectbox("Match", range(len(labels)), format_func=lambda i: labels[i])
    return {"name": labels[index], "latitude": matches[index]["latitude"],
            "longitude": matches[index]["longitude"]}


def history_view():
    history = read_df("""SELECT d.created, p.name AS city, a.name AS activity,
                                d.start_time, d.duration, ROUND(d.score) AS score, d.reasons
                         FROM decisions d
                         JOIN places p ON p.id = d.place_id
                         JOIN activities a ON a.id = d.activity_id
                         ORDER BY d.id DESC""")
    if history.empty:
        st.info("Nothing saved yet. Save a decision to see it here.")
        return
    st.dataframe(history, hide_index=True)
    st.caption("Average score of saved decisions, by activity")
    st.bar_chart(history.groupby("activity")["score"].mean())


def main():
    st.set_page_config(page_title="City Pulse", page_icon="💓", layout="wide")
    init_db()
    st.sidebar.header("Plan")
    names = read_df("SELECT name FROM activities ORDER BY id")["name"].tolist()
    activity = get_activity(st.sidebar.selectbox("Activity", names))
    duration = int(st.sidebar.number_input("Duration (hours)", 1, 4, 1))
    first_hour, last_hour = st.sidebar.slider("Free between (hour of day)", 0, 24, (6, 21))

    try:
        place = choose_place()
        if place is None:
            st.info("Enter a city in the sidebar.")
            return
        hours, now, air_ok = get_hours(place["latitude"], place["longitude"])
    except (OSError, ValueError, KeyError):
        st.error("Could not load weather data. Check your internet connection and retry.")
        return

    night = st.sidebar.toggle("Night theme", value=not 6 <= now.hour < 18)
    theme = "night" if night else "day"
    st.markdown(page_css(theme), unsafe_allow_html=True)
    if not air_ok:
        st.warning("Air quality is unavailable, so it is left out of the score.")

    scored = score_hours(hours, activity)
    window = best_window(scored, activity, now, duration, first_hour, last_hour)
    decide, saved = st.tabs(["Decide", "Saved decisions"])
    with decide:
        show_html(dashboard_html(place["name"], activity, scored, window, now, duration, theme),
                  DASHBOARD_HEIGHT)
        if window and st.button("Save this decision"):
            save_decision(place, activity["id"], now, window, duration)
            st.toast("Decision saved")
    with saved:
        history_view()
    st.caption("Weather data by [Open-Meteo.com](https://open-meteo.com/). "
               "Scores are rules of thumb, not health or safety advice.")


if __name__ == "__main__":
    main()