
"""VisionWell — Local Digital Wellness Dashboard."""

import math
import sqlite3
from datetime import datetime
from pathlib import Path

import pandas as pd
import streamlit as st
from streamlit_autorefresh import st_autorefresh
st_autorefresh(interval=5000, key="visionwell_refresh")

from config import COMFORT_RANGES, FEATURE_LABELS, FEATURE_ORDER, FEATURE_UNITS
from notification_service import get_alerts, get_new_alerts
from recommendations import evaluate_reading, get_recommendations

try:
    from prediction_service import predict_risk
except ImportError:
    predict_risk = None

try:
    from sensor_service import get_latest_sensor_readings
except ImportError:
    get_latest_sensor_readings = None

from notification_service import (
    get_alerts,
    get_new_alerts,
    send_desktop_notification,
)

# --------------------------------------------------
# Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="VisionWell | Digital Wellness",
    page_icon="👁️",
    layout="wide",
    initial_sidebar_state="expanded",
)

PROJECT_DIR = Path(__file__).resolve().parent
DB_PATH = PROJECT_DIR / "data" / "visionwell.db"


# --------------------------------------------------
# Styling
# --------------------------------------------------

st.markdown(
    """
    <style>
    @import url(
      'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap'
    );

    :root {
        --navy: #102A43;
        --teal: #0D9488;
        --ink: #172B4D;
        --muted: #6B7C93;
        --line: #E5EBF1;
        --canvas: #F5F8FB;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background: var(--canvas);
        color: var(--ink);
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #102A43, #163B55);
    }

    [data-testid="stSidebar"] * {
        color: #EAF2F8;
    }

    [data-testid="stSidebar"]
    [data-testid="stMarkdownContainer"] p {
        color: #B8CCDA;
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: .25rem 0 1rem;
    }

    .brand-mark {
        width: 42px;
        height: 42px;
        border-radius: 14px;
        background: linear-gradient(135deg, #2DD4BF, #0D9488);
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-size: 23px;
        font-weight: 800;
    }

    .brand-name {
        font-family: 'Manrope', sans-serif;
        font-size: 1.15rem;
        font-weight: 800;
        color: white;
    }

    .brand-sub {
        font-size: .72rem;
        color: #B8CCDA;
        letter-spacing: .08em;
    }

    .eyebrow {
        color: var(--teal);
        font-size: .75rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: .12em;
    }

    .page-title {
        font-family: 'Manrope', sans-serif;
        font-weight: 800;
        font-size: 2rem;
        letter-spacing: -.04em;
        color: var(--ink);
        margin: .25rem 0;
    }

    .page-subtitle {
        color: var(--muted);
        font-size: .96rem;
        margin-bottom: 1.2rem;
    }

    .panel {
        background: white;
        border: 1px solid var(--line);
        border-radius: 17px;
        padding: 18px 19px;
        box-shadow: 0 4px 18px #102a4309;
        height: 100%;
    }

    .panel-label {
        font-size: .8rem;
        font-weight: 700;
        color: #63758A;
        margin-bottom: 12px;
    }

    .metric-value {
        font-family: 'Manrope', sans-serif;
        font-size: 1.65rem;
        font-weight: 800;
        color: var(--ink);
        letter-spacing: -.04em;
    }

    .metric-unit {
        font-size: .8rem;
        font-weight: 600;
        color: var(--muted);
        margin-left: 4px;
    }

    .metric-foot {
        font-size: .76rem;
        color: var(--muted);
        margin-top: 8px;
    }

    .section-heading {
        font-family: 'Manrope', sans-serif;
        font-size: 1.08rem;
        font-weight: 800;
        color: var(--ink);
        margin: .25rem 0;
    }

    .section-caption {
        color: var(--muted);
        font-size: .83rem;
        margin-bottom: .8rem;
    }

    .hero {
        background: linear-gradient(135deg, #123A4A, #0D6B6B);
        color: white;
        border-radius: 20px;
        padding: 24px 26px;
        box-shadow: 0 12px 28px #0d6b6b25;
    }

    .hero-kicker {
        color: #B7F1E8;
        font-size: .74rem;
        font-weight: 800;
        letter-spacing: .1em;
    }

    .hero-title {
        font-family: 'Manrope', sans-serif;
        font-size: 1.5rem;
        font-weight: 800;
        color: white;
        margin: 8px 0;
    }

    .hero-copy {
        font-size: .88rem;
        color: #D5F2EE;
        line-height: 1.5;
    }

    .status-pill {
        display: inline-block;
        border-radius: 999px;
        padding: 6px 10px;
        font-size: .74rem;
        font-weight: 800;
        background: #E7F8EF;
        color: #19734A;
    }

    .status-muted {
        display: inline-block;
        border-radius: 999px;
        padding: 6px 10px;
        font-size: .74rem;
        font-weight: 800;
        background: #EAF0F6;
        color: #52677D;
    }

    .factor-row {
        display: flex;
        justify-content: space-between;
        gap: 10px;
        padding: 11px 0;
        border-bottom: 1px solid #EDF1F5;
        font-size: .84rem;
    }

    .factor-row:last-child {
        border-bottom: none;
    }

    .badge-ok {
        font-size: .73rem;
        font-weight: 800;
        color: #19734A;
        background: #E7F8EF;
        border-radius: 999px;
        padding: 5px 8px;
        white-space: nowrap;
    }

    .badge-watch {
        font-size: .73rem;
        font-weight: 800;
        color: #8B6508;
        background: #FFF4D6;
        border-radius: 999px;
        padding: 5px 8px;
        white-space: nowrap;
    }

    .empty-state {
        background: white;
        border: 1px dashed #C9D5E2;
        border-radius: 17px;
        padding: 24px;
    }

    .footer-note {
        text-align: center;
        color: #8190A3;
        font-size: .74rem;
        padding: 1.3rem 0 .5rem;
    }

    .stButton button {
        border-radius: 10px;
        font-weight: 700;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# Database
# --------------------------------------------------

def init_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS checkins (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                feeling INTEGER NOT NULL,
                note TEXT
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS readings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                recorded_at TEXT NOT NULL,
                distance_cm REAL NOT NULL,
                light_lux REAL NOT NULL,
                temperature_c REAL NOT NULL,
                humidity_percent REAL NOT NULL,
                co2_ppm REAL NOT NULL,
                risk_level TEXT
            )
            """
        )

        conn.commit()


def save_checkin(feeling: int, note: str):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            INSERT INTO checkins (created_at, feeling, note)
            VALUES (?, ?, ?)
            """,
            (
                datetime.now().astimezone().isoformat(timespec="seconds"),
                feeling,
                note.strip(),
            ),
        )
        conn.commit()


def load_checkins(limit: int = 100) -> pd.DataFrame:
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(
            """
            SELECT created_at, feeling, note
            FROM checkins
            ORDER BY id DESC
            LIMIT ?
            """,
            conn,
            params=(limit,),
        )



def load_history(limit: int = 500) -> pd.DataFrame:
    with sqlite3.connect(DB_PATH) as conn:
        history = pd.read_sql_query(
            """
            SELECT recorded_at, distance_cm, light_lux,
                   temperature_c, humidity_percent, co2_ppm, risk_level
            FROM readings
            ORDER BY recorded_at DESC, id DESC
            LIMIT ?
            """,
            conn,
            params=(limit,),
        )

    if not history.empty:
        history["recorded_at"] = pd.to_datetime(
            history["recorded_at"], errors="coerce", utc=True
        )
        history = history.dropna(subset=["recorded_at"])
        history = history.sort_values(
            "recorded_at", ascending=False
        ).reset_index(drop=True)

    return history




def record_reading(
    readings: dict,
    risk_level: str | None,
    received_at: str | None = None,
):
    """Save a sensor reading using its source timestamp when available."""

    if received_at:
        try:
            recorded_time = datetime.fromisoformat(
                received_at.replace("Z", "+00:00")
            )

            # Convert the source timestamp to local time for storage.
            recorded_at = recorded_time.astimezone().isoformat(
                timespec="seconds"
            )

        except (ValueError, TypeError):
            recorded_at = datetime.now().astimezone().isoformat(
                timespec="seconds"
            )
    else:
        recorded_at = datetime.now().astimezone().isoformat(
            timespec="seconds"
        )

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            INSERT INTO readings (
                recorded_at,
                distance_cm,
                light_lux,
                temperature_c,
                humidity_percent,
                co2_ppm,
                risk_level
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                recorded_at,
                readings["distance_cm"],
                readings["light_lux"],
                readings["temperature_c"],
                readings["humidity_percent"],
                readings["co2_ppm"],
                risk_level,
            ),
        )
        conn.commit()


# --------------------------------------------------
# Sensor data and AI prediction
# --------------------------------------------------

def normalize_readings(raw) -> dict | None:
    """Accept only complete, finite readings for all five model features."""

    if not isinstance(raw, dict):
        return None

    normalized = {}

    for feature in FEATURE_ORDER:
        try:
            value = float(raw[feature])
        except (KeyError, TypeError, ValueError):
            return None

        if not math.isfinite(value):
            return None

        normalized[feature] = value

    return normalized



def get_current_readings() -> dict | None:
    """Get the latest sensor values and preserve their timestamp."""

    if get_latest_sensor_readings is None:
        return None

    try:
        raw = get_latest_sensor_readings()

        if raw is None:
            st.session_state["current_received_at"] = None
            return None

        # Keep the timestamp separate from the model's input features.
        st.session_state["current_received_at"] = raw.get("received_at")

        return normalize_readings(raw)

    except Exception:
        # Keep connection details out of the user interface.
        st.session_state["current_received_at"] = None
        return None


def get_assessment(readings: dict) -> dict | None:
    """Run the model on actual incoming readings."""

    if predict_risk is None:
        return None

    try:
        result = predict_risk(**readings)

        if not isinstance(result, dict):
            return None

        if "risk_level" not in result:
            return None

        return result

    except Exception:
        return None



init_database()

readings = get_current_readings()

evaluations = (
    {
        feature: evaluate_reading(feature, readings[feature])
        for feature in FEATURE_ORDER
    }
    if readings is not None
    else {}
)

tips = get_recommendations(readings) if readings is not None else []

assessment = get_assessment(readings) if readings is not None else None

# --------------------------------------------------
# Global alert detection and notifications
# Runs on every dashboard refresh, regardless of page.
# --------------------------------------------------

if "previous_active_alerts" not in st.session_state:
    st.session_state["previous_active_alerts"] = set()

if readings is not None:
    current_alerts = get_alerts(readings)

    new_alerts, active_features = get_new_alerts(
        current_alerts,
        st.session_state["previous_active_alerts"],
    )

    st.session_state["previous_active_alerts"] = active_features

    for alert in new_alerts:
        # In-dashboard notification on whichever page is open
        st.toast(
            f"New alert: {alert['title']} — {alert['message']}",
            icon="⚠️",
        )

        # Windows notification, if enabled
        if st.session_state.get("desktop_notifications_enabled", True):
            try:
                send_desktop_notification(
                    title=f"VisionWell: {alert['title']}",
                    message=alert["message"],
                )
            except Exception:
                pass




# Record each new sensor update only once per dashboard session.
received_at = st.session_state.get("current_received_at")

if readings is not None and received_at:
    if st.session_state.get("last_recorded_received_at") != received_at:
        record_reading(
            readings,
            str(assessment["risk_level"]) if assessment else None,
            received_at=received_at,
        )

        st.session_state["last_recorded_received_at"] = received_at


if "desktop_notifications_enabled" not in st.session_state:
    st.session_state["desktop_notifications_enabled"] = True

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:
    st.markdown(
        """
        <div class="brand">
            <div class="brand-mark">◉</div>
            <div>
                <div class="brand-name">VisionWell</div>
                <div class="brand-sub">DIGITAL WELLNESS</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")
    st.caption("WORKSPACE")

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Live Sensors",
            "AI Assessment",
            "Alerts",
            "History & Check-in",
        ],
        label_visibility="collapsed",
    )

    # --------------------------------------------------
    # Notification settings
    # --------------------------------------------------

    st.markdown("---")
    st.subheader("Notification settings")

    st.toggle(
        "Windows desktop notifications",
        key="desktop_notifications_enabled",
        help=(
            "Enable or disable Windows desktop notifications. "
            "In-dashboard alerts remain visible when disabled."
        ),
    )

    st.caption(
        "Turn this off to silence VisionWell desktop notifications."
    )

    # --------------------------------------------------
    # Data source status
    # --------------------------------------------------

    st.markdown("---")
    st.caption("DATA SOURCE")

    if readings is None:
        st.markdown(
            '<span class="status-muted">● WAITING FOR DATA</span>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<span class="status-pill">● DATA RECEIVED</span>',
            unsafe_allow_html=True,
        )

    st.caption("Local-first • No cloud account required")


# --------------------------------------------------
# Page header
# --------------------------------------------------

st.markdown(
    """
    <div class="eyebrow">YOUR WELLNESS, AT A GLANCE</div>
    <div class="page-title">A clearer view of your workspace.</div>
    <div class="page-subtitle">
        Understand workspace comfort indicators and receive
        practical, non-medical suggestions.
    </div>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# Overview
# --------------------------------------------------

if page == "Overview":

    if readings is None:
        st.markdown(
            """
            <div class="hero">
                <div class="hero-kicker">WORKSPACE WELLNESS</div>
                <div class="hero-title">Your overview is ready.</div>
                <div class="hero-copy">
                    Current readings will appear here when the data source
                    provides a complete, valid set of measurements.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.write("")

        st.markdown(
            '<div class="empty-state">',
            unsafe_allow_html=True,
        )
        st.markdown("### Waiting for the first reading")
        st.write(
            "Your dashboard will display the five workspace indicators, "
            "comfort-range checks, and an AI assessment when available."
        )
        st.markdown("</div>", unsafe_allow_html=True)

        cols = st.columns(5)

        for col, feature in zip(cols, FEATURE_ORDER):
            with col:
                st.markdown(
                    f"""
                    <div class="panel">
                        <div class="panel-label">
                            {FEATURE_LABELS[feature]}
                        </div>
                        <div class="metric-value">—</div>
                        <div class="metric-foot">
                            {FEATURE_UNITS[feature]}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    else:
        outside_count = sum(
            item["level"] != "ok"
            for item in evaluations.values()
        )

        
        # Active comfort-range alerts
        overview_alerts = get_alerts(readings)

        if overview_alerts:
            st.warning(
                f"⚠️ {len(overview_alerts)} active "
                f"comfort-range alert(s)"
            )

            for alert in overview_alerts:
                st.markdown(
                    f"**{alert['title']}** — {alert['message']}"
                )

            if st.button("View all alerts", key="overview_view_alerts"):
                st.session_state["page"] = "Alerts"
                st.rerun()

        else:
            st.success("No active comfort-range alerts.")


        risk = (
            str(assessment["risk_level"])
            if assessment
            else "Assessment unavailable"
        )

        st.markdown(
            f"""
            <div class="hero">
                <div class="hero-kicker">CURRENT WORKSPACE CHECK</div>
                <div class="hero-title">
                    {outside_count} of 5 readings outside configured ranges
                </div>
                <div class="hero-copy">
                    AI risk category: {risk}. Comfort ranges are project
                    settings, not medical thresholds.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.write("")
        cols = st.columns(5)

        for col, feature in zip(cols, FEATURE_ORDER):
            item = evaluations[feature]
            cls = (
                "badge-ok"
                if item["level"] == "ok"
                else "badge-watch"
            )

            with col:
                st.markdown(
                    f"""
                    <div class="panel">
                        <div class="panel-label">{item['label']}</div>
                        <div class="metric-value">
                            {item['value']:g}
                        </div>
                        <div class="metric-foot">
                            Configured range:
                            {item['min']:g}–{item['max']:g} {item['unit']}
                        </div>
                        <br>
                        <span class="{cls}">{item['status']}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        st.write("")
        left, right = st.columns(2, gap="large")

        with left:
            st.markdown(
                '<div class="panel">'
                '<div class="section-heading">Comfort indicators</div>',
                unsafe_allow_html=True,
            )

            for item in evaluations.values():
                cls = (
                    "badge-ok"
                    if item["level"] == "ok"
                    else "badge-watch"
                )

                st.markdown(
                    f"""
                    <div class="factor-row">
                        <b>{item['label']}</b>
                        <span class="{cls}">{item['status']}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            st.markdown("</div>", unsafe_allow_html=True)

        with right:
            st.markdown(
                '<div class="panel">'
                '<div class="section-heading">Suggested actions</div>',
                unsafe_allow_html=True,
            )

            for tip in tips:
                st.markdown(f"**{tip['title']}**")
                st.write(tip["message"])
                st.markdown("---")

            st.markdown("</div>", unsafe_allow_html=True)


# --------------------------------------------------
# Live Sensors
# --------------------------------------------------

elif page == "Live Sensors":

    st.markdown(
        '<div class="section-heading">Workspace sensor readings</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="section-caption">'
        'Measurements appear here when a complete, valid reading is received.'
        '</div>',
        unsafe_allow_html=True,
    )

    if readings is None:
        st.info("Waiting for sensor data.")

        for feature in FEATURE_ORDER:
            col1, col2, col3 = st.columns([2, 1, 2])

            col1.write(f"**{FEATURE_LABELS[feature]}**")
            col2.write("—")

            limits = COMFORT_RANGES[feature]

            col3.write(
                f"Configured range: {limits['min']:g}–"
                f"{limits['max']:g} {FEATURE_UNITS[feature]}"
            )

    else:
        st.markdown(
            '<span class="status-pill">● DATA RECEIVED</span>',
            unsafe_allow_html=True,
        )
        st.write("")

        for feature in FEATURE_ORDER:
            item = evaluations[feature]
            col1, col2, col3 = st.columns([2, 1, 2])

            col1.write(f"**{item['label']}**")
            col2.write(f"{item['value']:g}")

            col3.write(
                f"Configured range: {item['min']:g}–"
                f"{item['max']:g} {item['unit']} · {item['status']}"
            )

            span = max(item["max"] - item["min"], 1)

            progress = min(
                1.0,
                max(0.0, (item["value"] - item["min"]) / span),
            )

            st.progress(progress)


# --------------------------------------------------
# AI Assessment
# --------------------------------------------------

elif page == "AI Assessment":

    st.markdown(
        '<div class="section-heading">AI risk assessment</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="section-caption">'
        'Risk results are displayed when readings and a prediction are available.'
        '</div>',
        unsafe_allow_html=True,
    )

    if readings is None:
        st.info(
            "An assessment will appear after the first valid set "
            "of readings is received."
        )

    elif assessment is None:
        st.info("A risk assessment is not available for the current reading.")

        st.markdown("### Current comfort-range check")

        for item in evaluations.values():
            st.write(
                f"**{item['label']}:** {item['value']:g} "
                f"{item['unit']} — {item['status']}"
            )

    else:
        st.markdown(
            f"""
            <div class="hero">
                <div class="hero-kicker">MODEL RESULT</div>
                <div class="hero-title">
                    Predicted risk: {assessment['risk_level']}
                </div>
                <div class="hero-copy">
                    This experimental result supports general wellness
                    awareness and is not a medical diagnosis.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        probabilities = assessment.get("probabilities", {})

        if isinstance(probabilities, dict) and probabilities:
            st.write("")
            st.markdown("### Model probabilities")

            prob_df = pd.DataFrame(
                [
                    {
                        "Risk category": str(label),
                        "Probability (%)": float(probability),
                    }
                    for label, probability in probabilities.items()
                ]
            )

            st.bar_chart(
                prob_df.set_index("Risk category")
            )

        st.markdown("### Reading evaluation")

        for item in evaluations.values():
            st.write(
                f"**{item['label']}:** {item['value']:g} "
                f"{item['unit']} — {item['status']}"
            )

        st.caption(
            "These model outputs are experimental and have not been "
            "validated for clinical use."
        )

# --------------------------------------------------
# Alerts
# --------------------------------------------------

elif page == "Alerts":

    st.markdown(
        '<div class="section-heading">Alerts & suggested actions</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-caption">'
        'Suggestions are based on current readings and configured ranges.'
        '</div>',
        unsafe_allow_html=True,
    )

    if readings is None:
        st.info(
            "No current alerts are available because no recent "
            "readings have been received."
        )

    else:
        current_alerts = get_alerts(readings)

        # Initialize alert history.
        if "alert_history" not in st.session_state:
            st.session_state["alert_history"] = {}

        alert_history = st.session_state["alert_history"]

        # Identify currently active alert features.
        current_features = {
            alert["feature"] for alert in current_alerts
        }

        # Mark previous alerts as resolved when readings return to range.
        for feature, item in alert_history.items():
            if (
                item["status"] == "Active"
                and feature not in current_features
            ):
                item["status"] = "Resolved"

        # Add new alerts or update existing active alerts.
        for alert in current_alerts:
            feature = alert["feature"]

            if (
                feature not in alert_history
                or alert_history[feature]["status"] == "Resolved"
            ):
                alert_history[feature] = {
                    **alert,
                    "status": "Active",
                }
            else:
                alert_history[feature].update(alert)
                alert_history[feature]["status"] = "Active"


        # Display active alerts.
        st.markdown("### Active alerts")

        active_history = [
            item for item in alert_history.values()
            if item["status"] == "Active"
        ]

        if not active_history:
            st.success("No active comfort-range alerts.")
        else:
            for alert in active_history:
                st.warning(
                    f"**{alert['title']}** — {alert['message']}"
                )

        # Display resolved alerts.
        st.markdown("### Resolved alerts")

        resolved_history = [
            item for item in alert_history.values()
            if item["status"] == "Resolved"
        ]

        if not resolved_history:
            st.caption("No resolved alerts to display yet.")
        else:
            for alert in resolved_history:
                st.info(
                    f"**Resolved: {alert['title']}** — "
                    f"{alert['message']}"
                )


# --------------------------------------------------
# History & Check-in
# --------------------------------------------------

elif page == "History & Check-in":

    st.markdown(
        '<div class="section-heading">History & wellbeing check-in</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="section-caption">'
        'Your wellbeing check-ins are stored locally on this computer.'
        '</div>',
        unsafe_allow_html=True,
    )

    with st.form("wellbeing_checkin", clear_on_submit=True):

        feeling = st.slider(
            "How do you feel right now?",
            min_value=1,
            max_value=5,
            value=3,
        )

        note = st.text_input(
            "Optional note",
            placeholder="e.g. My eyes feel tired after reading",
        )

        submitted = st.form_submit_button(
            "Save check-in",
            type="primary",
        )

        if submitted:
            save_checkin(feeling, note)
            st.success("Your check-in has been saved.")

    st.caption(
        "1 = tired or uncomfortable · 5 = comfortable or refreshed"
    )

    checkins = load_checkins()

    if not checkins.empty:
        st.markdown("### Recent check-ins")

        st.dataframe(
            checkins,
            use_container_width=True,
            hide_index=True,
        )

        st.download_button(
            "Export check-ins as CSV",
            data=checkins.to_csv(index=False).encode("utf-8"),
            file_name="visionwell_checkins.csv",
            mime="text/csv",
        )

    
    history = load_history()

    if not history.empty:
        st.markdown("### Reading history")

        history_display = history.copy()
        history_display["recorded_at"] = pd.to_datetime(
            history_display["recorded_at"],
            errors="coerce",
            utc=True,
        )

        history_display = (
            history_display
            .dropna(subset=["recorded_at"])
            .sort_values("recorded_at", ascending=False)
            .reset_index(drop=True)
        )

        # Separate charts keep different measurement scales readable.
        chart_config = [
            ("temperature_c", "Temperature (°C)"),
            ("humidity_percent", "Humidity (%)"),
            ("co2_ppm", "CO₂ level (ppm)"),
            ("distance_cm", "Viewing distance (cm)"),
            ("light_lux", "Ambient light (lux)"),
        ]

        for column, title in chart_config:
            st.markdown(f"#### {title}")

            chart_data = history_display[
                ["recorded_at", column]
            ].dropna()

            if not chart_data.empty:
                chart_data = (
                    chart_data
                    .sort_values("recorded_at")
                    .set_index("recorded_at")
                )
                st.line_chart(chart_data)

        # Display timestamps in local time in the table.
        table_display = history_display.copy()
        table_display["recorded_at"] = (
            table_display["recorded_at"]
            .dt.tz_convert(datetime.now().astimezone().tzinfo)
            .dt.strftime("%Y-%m-%d %H:%M:%S %Z")
        )

        st.markdown("#### Recorded readings")

        st.dataframe(
            table_display,
            use_container_width=True,
            hide_index=True,
        )

        st.download_button(
            "Export reading history as CSV",
            data=table_display.to_csv(index=False).encode("utf-8"),
            file_name="visionwell_reading_history.csv",
            mime="text/csv",
        )

    else:
        st.caption(
            "Reading history will appear after readings are received."
        )


# --------------------------------------------------
# Footer
# --------------------------------------------------

st.markdown(
    """
    <div class="footer-note">
        VisionWell · Experimental digital wellness support · Not a medical diagnosis
    </div>
    """,
    unsafe_allow_html=True,
)