"""Dashboard interaktif arus mudik: data historis, puncak, dan prakiraan SARIMAX."""
from pathlib import Path
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from sarimax_model import fit_sarimax
from peak_detector import detect_peaks

ROOT = Path(__file__).resolve().parents[1]


def build_dashboard(out=ROOT / "dashboard_mudik.html"):
    res = fit_sarimax()
    s = res["series"]
    peaks = detect_peaks(s)
    fc = res["forecast"]
    fig = make_subplots(rows=2, cols=1, shared_xaxes=True, subplot_titles=(
        "Volume kendaraan bulanan & prakiraan", "Skor-z musiman (deteksi puncak)"), vertical_spacing=0.1)
    fig.add_trace(go.Scatter(x=s.index, y=s.values, name="aktual", line=dict(color="#1565c0")), row=1, col=1)
    fig.add_trace(go.Scatter(x=fc.index, y=fc["forecast"], name="prakiraan", line=dict(color="#ef6c00", dash="dash")), row=1, col=1)
    fig.add_trace(go.Scatter(x=list(fc.index) + list(fc.index[::-1]), y=list(fc["upper"]) + list(fc["lower"][::-1]),
                             fill="toself", fillcolor="rgba(239,108,0,0.15)", line=dict(width=0), name="interval 80%"), row=1, col=1)
    fig.add_trace(go.Scatter(x=peaks.index[peaks["is_peak"]], y=peaks.loc[peaks["is_peak"], "volume"],
                             mode="markers", marker=dict(color="red", size=8), name="puncak"), row=1, col=1)
    fig.add_trace(go.Bar(x=peaks.index, y=peaks["z_score"], name="z-score", marker_color="#66bb6a"), row=2, col=1)
    fig.add_hline(y=1.5, line_dash="dot", row=2, col=1)
    fig.update_layout(title=f"Dashboard Arus Mudik - MAPE holdout {100*res['mape']:.1f}%", height=720, template="plotly_white")
    fig.write_html(out, include_plotlyjs="cdn")
    return out


if __name__ == "__main__":
    print("dashboard:", build_dashboard())
