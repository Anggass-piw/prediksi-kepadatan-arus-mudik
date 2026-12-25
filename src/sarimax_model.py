"""Model SARIMAX musiman untuk volume kendaraan arus mudik bulanan."""
from pathlib import Path
import warnings
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_percentage_error
from statsmodels.tsa.statespace.sarimax import SARIMAX

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parents[1]


def load_volume():
    df = pd.read_csv(ROOT / "data/mudik_volume.csv", parse_dates=["date"]).sort_values("date")
    return df.set_index("date")["volume_kendaraan"].asfreq("MS")


def fit_sarimax(series=None, order=(1, 1, 1), seasonal_order=(1, 0, 1, 12), forecast_steps=6):
    if series is None:
        series = load_volume()
    n_test = 12
    train, test = series.iloc[:-n_test], series.iloc[-n_test:]
    model = SARIMAX(np.log1p(train), order=order, seasonal_order=seasonal_order,
                    enforce_stationarity=False, enforce_invertibility=False)
    fit = model.fit(disp=False)
    pred_test = np.expm1(fit.get_forecast(n_test).predicted_mean)
    mape = float(mean_absolute_percentage_error(test, pred_test))
    final = SARIMAX(np.log1p(series), order=order, seasonal_order=seasonal_order,
                    enforce_stationarity=False, enforce_invertibility=False).fit(disp=False)
    fc = final.get_forecast(forecast_steps)
    idx = pd.date_range(series.index[-1] + pd.offsets.MonthBegin(1), periods=forecast_steps, freq="MS")
    out = pd.DataFrame({"forecast": np.expm1(fc.predicted_mean).to_numpy(),
                        "lower": np.expm1(fc.conf_int(alpha=0.2).iloc[:, 0]).to_numpy(),
                        "upper": np.expm1(fc.conf_int(alpha=0.2).iloc[:, 1]).to_numpy()}, index=idx)
    return {"series": series, "test": test, "pred_test": pd.Series(pred_test.to_numpy(), index=test.index),
            "forecast": out, "mape": mape, "aic": float(fit.aic)}


if __name__ == "__main__":
    res = fit_sarimax()
    print("MAPE holdout 12 bulan: %.2f%%" % (100 * res["mape"]), "| AIC:", round(res["aic"], 1))
    print(res["forecast"].round(0).to_string())
