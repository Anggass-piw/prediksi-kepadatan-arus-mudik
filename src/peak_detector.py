"""Deteksi bulan puncak arus mudik dengan skor-z bergulir."""
import pandas as pd


def detect_peaks(series, window=13, threshold=1.5):
    s = pd.Series(series, dtype=float)
    roll = s.rolling(window, center=True, min_periods=3)
    z = (s - roll.mean()) / (roll.std() + 1e-9)
    out = pd.DataFrame({"volume": s, "z_score": z.round(2), "is_peak": z > threshold})
    peak_months = out[out["is_peak"]].index.month
    out.attrs["peak_month_distribution"] = pd.Series(peak_months).value_counts().sort_index().to_dict()
    return out


if __name__ == "__main__":
    from sarimax_model import load_volume
    res = detect_peaks(load_volume())
    print("jumlah bulan puncak:", int(res["is_peak"].sum()))
    print(res[res["is_peak"]].sort_values("z_score", ascending=False).head(8).round(0).to_string())
