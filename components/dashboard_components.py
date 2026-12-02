"""VitalSync - Dashboard UI Components
Module: components.dashboard_components

Renders modern HealthTech styled metric cards, Plotly real-time vital graphs,
alert badges, accessibility theme modes (Dark & High Contrast), and educational
cloud-streaming panels.
"""

from typing import Dict, Any, List, Optional
import pandas as pd
import plotly.graph_objects as go
import streamlit as st


# Default Dark Mode Palette for HealthTech Dashboard (exported for compatibility)
THEME_BG = "#0A1128"
THEME_CARD = "#101D42"
THEME_BORDER = "#1E2D5A"
THEME_TEAL = "#00D2BE"
THEME_CYAN = "#00B4D8"
THEME_GREEN = "#10B981"
THEME_AMBER = "#F59E0B"
THEME_RED = "#EF4444"
THEME_TEXT_MUTED = "#94A3B8"
THEME_TEXT = "#F1F5F9"

THEMES: Dict[str, Dict[str, str]] = {
    "dark": {
        "bg": "#0A1128",
        "sidebar_bg": "#0D1633",
        "card": "#101D42",
        "card_alt": "#152554",
        "plot_bg": "#0C1635",
        "grid": "#1B2A52",
        "border": "#1E2D5A",
        "border_width": "1px",
        "header_start": "#0D1B3E",
        "header_end": "#0A1128",
        "teal": "#00D2BE",
        "cyan": "#00B4D8",
        "green": "#10B981",
        "amber": "#F59E0B",
        "red": "#EF4444",
        "text": "#F1F5F9",
        "text_muted": "#94A3B8",
        "normal_bg": "rgba(16, 185, 129, 0.12)",
        "normal_text": "#D1FAE5",
        "warning_bg": "rgba(245, 158, 11, 0.14)",
        "warning_text": "#FEF3C7",
        "high_bg": "rgba(239, 68, 68, 0.16)",
        "high_text": "#FEE2E2",
        "info_bg": "rgba(0, 210, 190, 0.08)",
    },
    "contrast": {
        "bg": "#000000",
        "sidebar_bg": "#050505",
        "card": "#0D0D0D",
        "card_alt": "#141414",
        "plot_bg": "#000000",
        "grid": "#3F3F46",
        "border": "#FFFFFF",
        "border_width": "2px",
        "header_start": "#000000",
        "header_end": "#111111",
        "teal": "#00FFFF",
        "cyan": "#38BDF8",
        "green": "#22C55E",
        "amber": "#FACC15",
        "red": "#FF4D4D",
        "text": "#FFFFFF",
        "text_muted": "#E2E8F0",
        "normal_bg": "#052E16",
        "normal_text": "#FFFFFF",
        "warning_bg": "#422006",
        "warning_text": "#FFFFFF",
        "high_bg": "#450A0A",
        "high_text": "#FFFFFF",
        "info_bg": "#082F49",
    },
}


def get_theme(theme_mode: str = "dark") -> Dict[str, str]:
    """Return the active color palette dictionary for 'dark' or 'contrast' mode."""
    return THEMES.get(theme_mode, THEMES["dark"])


def get_custom_css(theme_mode: str = "dark") -> str:
    """Returns custom CSS for Dark Mode or WCAG-friendly High Contrast Mode."""
    t = get_theme(theme_mode)
    return f"""
    <style>
        /* Main container & sidebar styling */
        .stApp {{
            background-color: {t["bg"]};
            color: {t["text"]};
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        }}
        [data-testid="stSidebar"] {{
            background-color: {t["sidebar_bg"]};
            border-right: {t["border_width"]} solid {t["border"]};
        }}
        [data-testid="stSidebar"] * {{
            color: {t["text"]};
        }}

        /* Metric card container */
        .vital-card {{
            background: linear-gradient(135deg, {t["card"]} 0%, {t["card_alt"]} 100%);
            border: {t["border_width"]} solid {t["border"]};
            border-radius: 12px;
            padding: 16px 20px;
            margin-bottom: 12px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.35);
            transition: transform 0.2s ease, border-color 0.2s ease;
        }}
        .vital-card:hover {{
            border-color: {t["teal"]};
        }}

        .vital-label {{
            font-size: 0.78rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: {t["text_muted"]};
            margin-bottom: 6px;
            font-weight: 700;
        }}

        .vital-value {{
            font-size: 1.85rem;
            font-weight: 800;
            color: {t["text"]};
            line-height: 1.1;
        }}

        .vital-unit {{
            font-size: 0.85rem;
            color: {t["text_muted"]};
            font-weight: 600;
            margin-left: 4px;
        }}

        .vital-subtitle {{
            font-size: 0.75rem;
            margin-top: 6px;
            color: {t["teal"]};
            font-weight: 600;
        }}

        /* Status badge */
        .status-badge {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 800;
            letter-spacing: 0.05em;
            text-transform: uppercase;
        }}
        .status-normal {{
            background-color: {t["normal_bg"]};
            color: {t["green"]};
            border: {t["border_width"]} solid {t["green"]};
        }}
        .status-warning {{
            background-color: {t["warning_bg"]};
            color: {t["amber"]};
            border: {t["border_width"]} solid {t["amber"]};
        }}
        .status-high {{
            background-color: {t["high_bg"]};
            color: {t["red"]};
            border: {t["border_width"]} solid {t["red"]};
        }}

        /* Header Banner */
        .header-bar {{
            background: linear-gradient(90deg, {t["header_start"]} 0%, {t["header_end"]} 100%);
            border: {t["border_width"]} solid {t["border"]};
            border-bottom: 3px solid {t["teal"]};
            padding: 14px 20px;
            border-radius: 12px;
            margin-bottom: 16px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 10px;
        }}

        /* Alert Box */
        .alert-banner {{
            padding: 14px 18px;
            border-radius: 10px;
            margin-bottom: 18px;
            border: {t["border_width"]} solid {t["border"]};
            border-left: 6px solid;
            font-size: 0.92rem;
            line-height: 1.45;
        }}
        .alert-banner-normal {{
            background-color: {t["normal_bg"]};
            border-left-color: {t["green"]};
            color: {t["normal_text"]};
        }}
        .alert-banner-warning {{
            background-color: {t["warning_bg"]};
            border-left-color: {t["amber"]};
            color: {t["warning_text"]};
        }}
        .alert-banner-high {{
            background-color: {t["high_bg"]};
            border-left-color: {t["red"]};
            color: {t["high_text"]};
        }}

        /* Helper info boxes */
        .helper-box {{
            background: {t["info_bg"]};
            border: {t["border_width"]} solid {t["border"]};
            border-left: 4px solid {t["teal"]};
            padding: 10px 12px;
            border-radius: 8px;
            font-size: 0.8rem;
            line-height: 1.45;
            color: {t["text"]};
            margin-top: 6px;
            margin-bottom: 8px;
        }}
    </style>
    """


def render_header(
    reading: Dict[str, Any],
    evaluation: Dict[str, Any],
    theme_mode: str = "dark",
) -> None:
    """Render top brand and live device status banner."""
    t = get_theme(theme_mode)
    device_id = reading.get("device_id", "FIT-101")
    timestamp = reading.get("timestamp", "N/A")
    severity = evaluation.get("severity", "NORMAL")
    scenario = reading.get("scenario", "Normal")
    mode_label = "HIGH CONTRAST" if theme_mode == "contrast" else "DARK MODE"

    status_class = "status-normal"
    status_label = "NORMAL"
    if severity == "HIGH":
        status_class = "status-high"
        status_label = "CRITICAL ALERT"
    elif severity == "WARNING":
        status_class = "status-warning"
        status_label = "WARNING"

    header_html = f"""
    <div class="header-bar">
        <div>
            <span style="font-size: 1.6rem; font-weight: 800; color: {t["teal"]}; letter-spacing: -0.02em;">
                VitalSync
            </span>
            <span style="font-size: 0.85rem; color: {t["text_muted"]}; margin-left: 12px; font-weight: 500;">
                Real-Time Health Monitoring &amp; Anomaly Detection
            </span>
        </div>
        <div style="text-align: right;">
            <span style="font-size: 0.75rem; color: {t["text_muted"]}; margin-right: 12px;">
                DEVICE: <b style="color: {t["text"]};">{device_id}</b> | SCENARIO: <b style="color: {t["cyan"]};">{scenario}</b> | THEME: <b style="color: {t["teal"]};">{mode_label}</b>
            </span>
            <span class="status-badge {status_class}">● {status_label}</span>
            <div style="font-size: 0.72rem; color: {t["text_muted"]}; margin-top: 4px;">
                TIMESTAMP: {timestamp}
            </div>
        </div>
    </div>
    """
    st.markdown(header_html, unsafe_allow_html=True)


def render_vital_cards(
    reading: Dict[str, Any],
    evaluation: Dict[str, Any],
    theme_mode: str = "dark",
) -> None:
    """Render 6 vital sign metric cards in columns."""
    t = get_theme(theme_mode)
    hr = reading.get("heart_rate", "--")
    sys_bp = reading.get("systolic_bp", "--")
    dia_bp = reading.get("diastolic_bp", "--")
    spo2 = reading.get("spo2", "--")
    temp = reading.get("temperature", "--")
    activity = reading.get("activity", "Resting")
    status = evaluation.get("status", "Normal")
    severity = evaluation.get("severity", "NORMAL")

    col1, col2, col3, col4, col5, col6 = st.columns(6)

    def get_color_for_metric(metric_names: List[str]) -> str:
        param_flagged = evaluation.get("parameter", "")
        all_details = " ".join(evaluation.get("details", []))
        all_rules = " ".join(evaluation.get("rules_triggered", []))
        combined_text = f"{param_flagged} {all_details} {all_rules}".lower()
        if any(name.lower() in combined_text for name in metric_names):
            if any(
                ("crit" in r.lower() or "crisis" in r.lower())
                and any(name.lower() in r.lower() for name in metric_names)
                for r in evaluation.get("rules_triggered", [])
            ):
                return t["red"]
            if severity == "HIGH" and any(name.lower() in param_flagged.lower() for name in metric_names):
                return t["red"]
            return t["amber"]
        return t["teal"]

    hr_color = get_color_for_metric(["Heart Rate", "HR", "Tachycardia", "Bradycardia"])
    bp_color = get_color_for_metric(["Blood Pressure", "BP", "Systolic", "Diastolic", "Hypertension", "Hypertensive"])
    spo2_color = get_color_for_metric(["Oxygen", "SpO2", "Hypoxia", "Desaturation"])
    temp_color = get_color_for_metric(["Temperature", "Temp", "Fever", "Hypothermia"])

    with col1:
        st.markdown(f"""
        <div class="vital-card">
            <div class="vital-label">Heart Rate</div>
            <div class="vital-value" style="color: {hr_color};">{hr}<span class="vital-unit">BPM</span></div>
            <div class="vital-subtitle">Normal: 60-100</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="vital-card">
            <div class="vital-label">Blood Pressure</div>
            <div class="vital-value" style="color: {bp_color}; font-size: 1.55rem;">{sys_bp}/{dia_bp}<span class="vital-unit">mmHg</span></div>
            <div class="vital-subtitle">Normal: &lt;130/85</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="vital-card">
            <div class="vital-label">Oxygen Saturation</div>
            <div class="vital-value" style="color: {spo2_color};">{spo2}<span class="vital-unit">%</span></div>
            <div class="vital-subtitle">Normal: &ge;95%</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="vital-card">
            <div class="vital-label">Temperature</div>
            <div class="vital-value" style="color: {temp_color};">{temp}<span class="vital-unit">&deg;C</span></div>
            <div class="vital-subtitle">Normal: 36.1-37.5</div>
        </div>
        """, unsafe_allow_html=True)

    with col5:
        st.markdown(f"""
        <div class="vital-card">
            <div class="vital-label">Current Activity</div>
            <div class="vital-value" style="font-size: 1.55rem; color: {t["cyan"]};">{activity}</div>
            <div class="vital-subtitle">Context Filter</div>
        </div>
        """, unsafe_allow_html=True)

    with col6:
        status_color = t["green"] if severity == "NORMAL" else (t["amber"] if severity == "WARNING" else t["red"])
        st.markdown(f"""
        <div class="vital-card">
            <div class="vital-label">Detection Status</div>
            <div class="vital-value" style="font-size: 1.25rem; color: {status_color};">{status}</div>
            <div class="vital-subtitle">Rule Engine Active</div>
        </div>
        """, unsafe_allow_html=True)


def render_alert_banner(evaluation: Dict[str, Any], theme_mode: str = "dark") -> None:
    """Render an active notification explaining triggered rules or showing normal health state."""
    severity = evaluation.get("severity", "NORMAL")
    reason = evaluation.get("reason", "Vitals operating within expected physiological parameters.")
    rule = evaluation.get("rule_triggered", "RULE_NORMAL_OPERATION")
    details = evaluation.get("details", [])

    if severity == "HIGH":
        banner_class = "alert-banner-high"
        icon = "🚨 <b>CRITICAL HEALTH ALERT:</b>"
    elif severity == "WARNING":
        banner_class = "alert-banner-warning"
        icon = "⚠️ <b>WARNING ANOMALY DETECTED:</b>"
    else:
        banner_class = "alert-banner-normal"
        icon = "✅ <b>NORMAL SYSTEM STATUS:</b>"

    details_html = ""
    if len(details) > 1:
        details_html = "<ul style='margin: 6px 0 0 18px; padding: 0;'>" + "".join(f"<li>{d}</li>" for d in details) + "</ul>"

    st.markdown(f"""
    <div class="alert-banner {banner_class}">
        <div>{icon} {reason}</div>
        <div style="font-size: 0.76rem; opacity: 0.9; margin-top: 4px;">
            Triggered Rule ID: <code>{rule}</code>
        </div>
        {details_html}
    </div>
    """, unsafe_allow_html=True)


def create_plotly_chart(
    df: pd.DataFrame,
    y_col: str,
    title: str,
    y_label: str,
    line_color: str,
    threshold_warn: Optional[float] = None,
    threshold_crit: Optional[float] = None,
    threshold_label_warn: str = "Warning",
    threshold_label_crit: str = "Critical",
    secondary_col: Optional[str] = None,
    secondary_color: Optional[str] = None,
    secondary_label: Optional[str] = None,
    theme_mode: str = "dark",
) -> go.Figure:
    """Generates a styled Plotly time-series chart adapted for Dark or High Contrast mode."""
    t = get_theme(theme_mode)
    fig = go.Figure()

    if df.empty or y_col not in df.columns:
        fig.add_annotation(
            text="Waiting for streaming data...",
            xref="paper", yref="paper",
            x=0.5, y=0.5, showarrow=False,
            font=dict(color=t["text_muted"], size=13),
        )
        fig.update_layout(
            paper_bgcolor=t["card"],
            plot_bgcolor=t["plot_bg"],
            height=250,
            margin=dict(l=40, r=20, t=40, b=30),
        )
        return fig

    x_vals = df["timestamp"].apply(lambda ts: str(ts).split()[-1] if " " in str(ts) else str(ts))
    line_width = 3.2 if theme_mode == "contrast" else 2.5
    marker_size = 6 if theme_mode == "contrast" else 5

    # Main primary line
    fig.add_trace(go.Scatter(
        x=x_vals,
        y=df[y_col],
        mode="lines+markers",
        name=title,
        line=dict(color=line_color, width=line_width),
        marker=dict(size=marker_size, color=line_color),
        hovertemplate="Time: %{x}<br>" + title + ": %{y} " + y_label + "<extra></extra>",
    ))

    # Optional secondary line (e.g. Diastolic BP)
    if secondary_col and secondary_col in df.columns:
        fig.add_trace(go.Scatter(
            x=x_vals,
            y=df[secondary_col],
            mode="lines+markers",
            name=secondary_label or secondary_col,
            line=dict(color=secondary_color or t["cyan"], width=2.5 if theme_mode == "contrast" else 2.0, dash="dot"),
            marker=dict(size=marker_size - 1),
            hovertemplate="Time: %{x}<br>" + (secondary_label or secondary_col) + ": %{y}<extra></extra>",
        ))

    # Warning Threshold Line
    if threshold_warn is not None:
        fig.add_hline(
            y=threshold_warn,
            line_dash="dash",
            line_color=t["amber"],
            annotation_text=f"{threshold_label_warn} ({threshold_warn})",
            annotation_position="top right",
            annotation_font=dict(size=10, color=t["amber"]),
        )

    # Critical Threshold Line
    if threshold_crit is not None:
        fig.add_hline(
            y=threshold_crit,
            line_dash="dot",
            line_color=t["red"],
            annotation_text=f"{threshold_label_crit} ({threshold_crit})",
            annotation_position="bottom right",
            annotation_font=dict(size=10, color=t["red"]),
        )

    # Layout styling for Dark or High Contrast UI
    fig.update_layout(
        title=dict(
            text=f"<b>{title}</b>",
            font=dict(color=t["text"], size=13),
            x=0.03, y=0.92,
        ),
        paper_bgcolor=t["card"],
        plot_bgcolor=t["plot_bg"],
        height=260,
        margin=dict(l=45, r=25, t=35, b=30),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(size=10, color=t["text_muted"]),
        ),
        xaxis=dict(
            showgrid=True,
            gridcolor=t["grid"],
            tickfont=dict(color=t["text_muted"], size=9),
            showticklabels=True,
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor=t["grid"],
            tickfont=dict(color=t["text_muted"], size=9),
            title=dict(text=y_label, font=dict(color=t["text_muted"], size=10)),
        ),
    )

    return fig
