from __future__ import annotations

import calendar
import json
import math
import sqlite3
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

from flask import Flask, render_template, request

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "india_profile.json"
DB_PATH = BASE_DIR / "data" / "market.db"

with DATA_PATH.open("r", encoding="utf-8") as f:
    INDIA_PROFILE = json.load(f)

STATES = INDIA_PROFILE["states"]
CROPS = INDIA_PROFILE["crops"]
REGION_MULTIPLIERS = INDIA_PROFILE["region_multipliers"]
CLIMATE_ZONE_MULTIPLIERS = INDIA_PROFILE["climate_zone_multipliers"]
CONDITION_MULTIPLIERS = INDIA_PROFILE["climate_conditions"]


@dataclass
class LinearSeasonModel:
    coefficients: List[float]
    base_year: int

    def predict(self, year: int, month: int) -> float:
        angle = 2 * math.pi * (month - 1) / 12
        time_index = (year - self.base_year) * 12 + (month - 1)
        features = [1.0, float(time_index), math.sin(angle), math.cos(angle)]
        return sum(w * v for w, v in zip(self.coefficients, features))


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = get_conn()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS observations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            observed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            state TEXT NOT NULL,
            region TEXT NOT NULL,
            crop TEXT NOT NULL,
            climate_condition TEXT NOT NULL,
            price_per_quintal REAL NOT NULL,
            source TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def save_observation(
    state: str,
    region: str,
    crop: str,
    climate_condition: str,
    price_per_quintal: float,
    source: str,
) -> None:
    conn = get_conn()
    cur = conn.execute(
        """
        INSERT INTO observations (state, region, crop, climate_condition, price_per_quintal, source)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (state, region, crop, climate_condition, float(price_per_quintal), source),
    )
    row_id = cur.lastrowid
    conn.commit()
    conn.close()
    return int(row_id)


def get_observation_by_id(obs_id: int) -> Optional[dict]:
    conn = get_conn()
    row = conn.execute(
        """
        SELECT id, observed_at, state, region, crop, climate_condition, price_per_quintal, source
        FROM observations
        WHERE id = ?
        """,
        (obs_id,),
    ).fetchone()
    conn.close()
    return dict(row) if row else None


def recent_observations(limit: int = 20) -> List[dict]:
    conn = get_conn()
    rows = conn.execute(
        """
        SELECT id, observed_at, state, region, crop, climate_condition, price_per_quintal, source
        FROM observations
        ORDER BY id DESC
        LIMIT ?
        """,
        (limit,),
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def model_observations(crop: str, region: str, state: Optional[str]) -> List[dict]:
    conn = get_conn()
    if state:
        rows = conn.execute(
            """
            SELECT CAST(strftime('%Y', observed_at) AS INTEGER) AS year,
                   CAST(strftime('%m', observed_at) AS INTEGER) AS month,
                   price_per_quintal
            FROM observations
            WHERE crop = ? AND region = ? AND state = ?
            """,
            (crop, region, state),
        ).fetchall()
    else:
        rows = conn.execute(
            """
            SELECT CAST(strftime('%Y', observed_at) AS INTEGER) AS year,
                   CAST(strftime('%m', observed_at) AS INTEGER) AS month,
                   price_per_quintal
            FROM observations
            WHERE crop = ? AND region = ?
            """,
            (crop, region),
        ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def _solve_linear_regression(x_rows: List[List[float]], y_vals: List[float]) -> List[float]:
    feature_count = len(x_rows[0])
    xtx = [[0.0 for _ in range(feature_count)] for _ in range(feature_count)]
    xty = [0.0 for _ in range(feature_count)]

    for row, y in zip(x_rows, y_vals):
        for i in range(feature_count):
            xty[i] += row[i] * y
            for j in range(feature_count):
                xtx[i][j] += row[i] * row[j]

    return _gaussian_elimination(xtx, xty)


def _gaussian_elimination(a: List[List[float]], b: List[float]) -> List[float]:
    n = len(b)
    for i in range(n):
        max_row = max(range(i, n), key=lambda r: abs(a[r][i]))
        a[i], a[max_row] = a[max_row], a[i]
        b[i], b[max_row] = b[max_row], b[i]

        pivot = a[i][i] if abs(a[i][i]) > 1e-9 else 1e-9
        for j in range(i, n):
            a[i][j] /= pivot
        b[i] /= pivot

        for r in range(n):
            if r == i:
                continue
            factor = a[r][i]
            for c in range(i, n):
                a[r][c] -= factor * a[i][c]
            b[r] -= factor * b[i]

    return b


def signal_from_change(change_pct: float | None) -> Dict[str, str]:
    if change_pct is None:
        return {"label": "-", "css_class": "stable"}
    if change_pct > 1.5:
        return {"label": "Up", "css_class": "up"}
    if change_pct < -1.5:
        return {"label": "Down", "css_class": "down"}
    return {"label": "Stable", "css_class": "stable"}


def parse_float(value: str) -> Optional[float]:
    raw = (value or "").strip()
    if not raw:
        return None
    try:
        return float(raw)
    except ValueError:
        return None


def filter_states(selected_state: str, selected_region: str) -> List[dict]:
    rows = STATES
    if selected_state != "all":
        rows = [s for s in rows if s["name"] == selected_state]
    if selected_region != "all":
        rows = [s for s in rows if s["region"] == selected_region]
    return rows


def state_by_name(state_name: str) -> Optional[dict]:
    for state in STATES:
        if state["name"] == state_name:
            return state
    return None


def selected_crops(selected_crop: str) -> List[str]:
    if selected_crop == "all":
        return sorted(CROPS.keys())
    return [selected_crop] if selected_crop in CROPS else ["Wheat"]


def representative_state(selected_state: str, selected_region: str) -> dict:
    if selected_state != "all":
        for s in STATES:
            if s["name"] == selected_state:
                return s

    candidates = STATES if selected_region == "all" else [s for s in STATES if s["region"] == selected_region]
    if not candidates:
        candidates = STATES

    avg_agri = sum(s["agri_index"] for s in candidates) / len(candidates)
    avg_cost = sum(s["cost_index"] for s in candidates) / len(candidates)

    return {
        "name": "India" if selected_region == "all" else f"India - {selected_region}",
        "region": selected_region if selected_region != "all" else "Central",
        "climate_zone": "Tropical Wet",
        "agri_index": avg_agri,
        "cost_index": avg_cost,
    }


def current_price_for(state_row: dict, crop_name: str, climate_condition: str, month: int) -> int:
    crop = CROPS[crop_name]
    seasonal_factor = crop["seasonal_index"][month - 1]
    base = crop["base_price_per_quintal"]
    region_factor = REGION_MULTIPLIERS.get(state_row["region"], 1.0)
    zone_factor = CLIMATE_ZONE_MULTIPLIERS.get(state_row["climate_zone"], 1.0)
    state_factor = state_row["cost_index"]
    condition_factor = CONDITION_MULTIPLIERS.get(climate_condition, 1.0)

    price = base * seasonal_factor * region_factor * zone_factor * state_factor * condition_factor
    return max(1, round(price))


def build_current_price_rows(state_rows: List[dict], crop_names: List[str], climate_condition: str) -> List[dict]:
    month = datetime.utcnow().month
    rows = []

    for state in state_rows:
        for crop_name in crop_names:
            rows.append(
                {
                    "state": state["name"],
                    "region": state["region"],
                    "climate_zone": state["climate_zone"],
                    "crop": crop_name,
                    "price_per_quintal": current_price_for(state, crop_name, climate_condition, month),
                }
            )

    return sorted(rows, key=lambda x: (x["state"], x["crop"]))


def build_production_rows(state_rows: List[dict], crop_names: List[str], selected_year: str) -> List[dict]:
    current_year = datetime.utcnow().year
    years = list(range(current_year - 4, current_year + 1))
    rows = []

    for state in state_rows:
        for crop_name in crop_names:
            crop = CROPS[crop_name]
            region_factor = REGION_MULTIPLIERS.get(state["region"], 1.0)
            agri_factor = state["agri_index"]
            zone_factor = CLIMATE_ZONE_MULTIPLIERS.get(state["climate_zone"], 1.0)

            for year in years:
                if selected_year != "all" and str(year) != selected_year:
                    continue
                growth_years = year - years[0]
                tonnes = (
                    crop["base_production_tonnes"]
                    * agri_factor
                    * (1 + crop["production_growth"]) ** growth_years
                    * region_factor
                    * (2 - zone_factor / 2)
                )
                rows.append(
                    {
                        "year": year,
                        "state": state["name"],
                        "region": state["region"],
                        "crop": crop_name,
                        "amount_tonnes": max(1, round(tonnes)),
                    }
                )

    return sorted(rows, key=lambda x: (x["year"], x["state"], x["crop"]), reverse=True)


def aggregate_production(rows: List[dict]) -> List[dict]:
    totals: Dict[int, int] = {}
    for row in rows:
        totals[row["year"]] = totals.get(row["year"], 0) + row["amount_tonnes"]

    if not totals:
        return []

    max_total = max(totals.values())
    output = []
    for year in sorted(totals):
        total = totals[year]
        output.append(
            {
                "year": year,
                "total_tonnes": total,
                "total_million": round(total / 1_000_000, 2),
                "width_pct": round(max(8.0, (total / max_total) * 100), 2),
            }
        )
    return output


def train_model(state_row: dict, crop_name: str) -> LinearSeasonModel:
    crop = CROPS[crop_name]
    base_year = datetime.utcnow().year - 7

    x_rows: List[List[float]] = []
    y_vals: List[float] = []

    for year in range(base_year, datetime.utcnow().year + 1):
        for month in range(1, 13):
            time_idx = (year - base_year) * 12 + (month - 1)
            angle = 2 * math.pi * (month - 1) / 12
            seasonal = crop["seasonal_index"][month - 1]

            synthetic_price = (
                crop["base_price_per_quintal"]
                * (1 + crop["annual_price_growth"]) ** (year - base_year)
                * seasonal
                * REGION_MULTIPLIERS.get(state_row["region"], 1.0)
                * CLIMATE_ZONE_MULTIPLIERS.get(state_row["climate_zone"], 1.0)
                * state_row["cost_index"]
            )

            x_rows.append([1.0, float(time_idx), math.sin(angle), math.cos(angle)])
            y_vals.append(float(synthetic_price))

    state_name = None if state_row["name"].startswith("India") else state_row["name"]
    obs_rows = model_observations(crop_name, state_row["region"], state_name)

    for obs in obs_rows:
        if not obs["year"] or not obs["month"]:
            continue
        time_idx = (int(obs["year"]) - base_year) * 12 + (int(obs["month"]) - 1)
        angle = 2 * math.pi * (int(obs["month"]) - 1) / 12
        features = [1.0, float(time_idx), math.sin(angle), math.cos(angle)]

        for _ in range(3):
            x_rows.append(features)
            y_vals.append(float(obs["price_per_quintal"]))

    coeffs = _solve_linear_regression(x_rows, y_vals)
    return LinearSeasonModel(coefficients=coeffs, base_year=base_year)


def build_forecast_rows(
    state_row: dict,
    crop_name: str,
    climate_condition: str,
    months: int = 12,
    anchor_price: Optional[float] = None,
) -> List[dict]:
    model = train_model(state_row, crop_name)
    now = datetime.utcnow()
    condition_multiplier = CONDITION_MULTIPLIERS.get(climate_condition, 1.0)

    raw_prices = []
    for i in range(months):
        absolute_month = now.month + i
        year = now.year + (absolute_month - 1) // 12
        month = ((absolute_month - 1) % 12) + 1
        predicted = max(1.0, model.predict(year, month) * condition_multiplier)
        raw_prices.append((year, month, predicted))

    if anchor_price and raw_prices[0][2] > 0:
        factor = float(anchor_price) / raw_prices[0][2]
        raw_prices = [(y, m, p * factor) for y, m, p in raw_prices]

    rows = []
    prev = None
    for year, month, predicted in raw_prices:
        rounded = max(1, round(predicted))
        change_pct = None if prev is None else ((rounded - prev) / prev) * 100
        rows.append(
            {
                "year": year,
                "month_name": calendar.month_abbr[month],
                "predicted_price_per_quintal": rounded,
                "monthly_change_pct": None if change_pct is None else round(change_pct, 2),
                "signal": signal_from_change(None if change_pct is None else round(change_pct, 2)),
            }
        )
        prev = rounded

    return rows


init_db()


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        selected_state = request.form.get("location", "all")
        selected_crop = request.form.get("crop", "all")
        selected_condition = request.form.get("climate_condition", "normal")
        entered_price = parse_float(request.form.get("entered_price", ""))
    else:
        selected_state = request.args.get("location", "all")
        selected_crop = request.args.get("crop", "all")
        selected_condition = request.args.get("climate_condition", "normal")
        entered_price = None

    selected_year = "all"
    selected_region = "all"
    selected_state_row = state_by_name(selected_state) if selected_state != "all" else None
    if selected_state_row:
        selected_region = selected_state_row["region"]

    if selected_condition not in CONDITION_MULTIPLIERS:
        selected_condition = "normal"

    state_rows = filter_states(selected_state, selected_region)
    if not state_rows:
        state_rows = STATES

    crop_names = selected_crops(selected_crop)

    current_rows = build_current_price_rows(state_rows, crop_names, selected_condition)
    avg_quintal = round(sum(r["price_per_quintal"] for r in current_rows) / len(current_rows)) if current_rows else 0
    price_summary = {
        "records": len(current_rows),
        "avg_price_per_quintal": avg_quintal,
        "avg_price_per_kg": round(avg_quintal / 100, 2) if avg_quintal else 0,
    }

    production_rows = build_production_rows(state_rows, crop_names, selected_year)
    production_trend = aggregate_production(build_production_rows(state_rows, crop_names, "all"))

    focus_state = representative_state(selected_state, selected_region)
    focus_crop = crop_names[0] if crop_names else "Wheat"
    suggested_price = current_price_for(focus_state, focus_crop, selected_condition, datetime.utcnow().month)

    analysis_result = None
    latest_saved = None
    effective_anchor = None
    if request.method == "POST":
        used_price = entered_price if entered_price is not None else suggested_price
        source = "user_entered" if entered_price is not None else "system_suggested"

        saved_id = save_observation(
            state=focus_state["name"],
            region=focus_state["region"],
            crop=focus_crop,
            climate_condition=selected_condition,
            price_per_quintal=used_price,
            source=source,
        )
        latest_saved = get_observation_by_id(saved_id)

        analysis_result = {
            "message": "Input processed and saved to database. This record will be used for future predictions.",
            "suggested_price": suggested_price,
            "used_price": round(used_price, 2),
            "source": source,
            "saved_id": saved_id,
        }
        effective_anchor = used_price

    forecast_rows = build_forecast_rows(
        focus_state,
        focus_crop,
        selected_condition,
        months=12,
        anchor_price=effective_anchor,
    )

    first_price = forecast_rows[0]["predicted_price_per_quintal"] if forecast_rows else 0
    last_price = forecast_rows[-1]["predicted_price_per_quintal"] if forecast_rows else 0
    yearly_change = ((last_price - first_price) / first_price) * 100 if first_price else 0

    current_year = datetime.utcnow().year
    years = [str(y) for y in range(current_year - 4, current_year + 1)]

    return render_template(
        "index.html",
        updated_date=INDIA_PROFILE["updated_date"],
        states=sorted(s["name"] for s in STATES),
        regions=INDIA_PROFILE["regions"],
        crops=sorted(CROPS.keys()),
        years=sorted(years, reverse=True),
        climate_conditions=list(CONDITION_MULTIPLIERS.keys()),
        selected_state=selected_state,
        selected_region=selected_region,
        selected_crop=selected_crop,
        selected_year=selected_year,
        selected_condition=selected_condition,
        current_price_rows=current_rows,
        price_summary=price_summary,
        production_rows=production_rows,
        production_trend=production_trend,
        forecast_rows=forecast_rows,
        forecast_summary={
            "state": focus_state["name"],
            "region": focus_state["region"],
            "crop": focus_crop,
            "climate_condition": selected_condition,
            "avg_price_per_quintal": round(
                sum(r["predicted_price_per_quintal"] for r in forecast_rows) / len(forecast_rows)
            )
            if forecast_rows
            else 0,
            "predicted_yearly_change_percent": round(yearly_change, 2),
        },
        analysis_result=analysis_result,
        latest_saved=latest_saved,
        recent_observations=recent_observations(20),
    )


if __name__ == "__main__":
    app.run(debug=True)
