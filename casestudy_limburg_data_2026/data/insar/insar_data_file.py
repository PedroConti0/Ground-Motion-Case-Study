from pathlib import Path
import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def read_insar_data(track_type="asc"):
  if track_type == "asc":
    path = Path(__file__).resolve().parent / "sentinel1_asc_t088_limburg.csv"
  elif track_type == "dsc":
    path = Path(__file__).resolve().parent / "sentinel1_dsc_t037_limburg.csv"
  else:
    raise ValueError(
        f"Unsupported track_type '{track_type}'. Expected 'asc' or 'dsc'."
    )

  return pd.read_csv(path)


def extract_dates_and_displacement(insar_data):
  # Extract the dates from the .csv file
  dates = pd.to_datetime(
      insar_data.filter(regex="^d_20").columns, format="d_%Y%m%d"
  )

  # Extract the displacement data from the .csv file
  displacement_data = insar_data.filter(regex="^d_20")

  # Calculate the nr of days between the observations where the first observation is day 0
  days = (dates - dates[0]).days
  years = days / 365

  return dates, displacement_data, years


def plot_points(insar_data, ax=None, markersize=3, show=True):
  """Plot the locations of all InSAR point scatterers."""
  if ax is None:
    fig, ax = plt.subplots(figsize=(10, 10))
  else:
    fig = ax.figure

  ax.plot(
      insar_data["pnt_lon"],
      insar_data["pnt_lat"],
      ".",
      markersize=markersize,
      label="InSAR Point Scatterers",
  )
  ax.set_xlabel("Longitude")
  ax.set_ylabel("Latitude")
  ax.set_aspect("equal", adjustable="datalim")
  ax.grid(True, linestyle="--", alpha=0.3)

  if show and ax is None:
    plt.tight_layout()
    plt.show()

  return fig, ax


def plot_timeseries(
    insar_data, dates, displacement_data, pnt_idx=20, figsize=(15, 4)
):
  """Plot the spatial location and displacement time series for a given point index."""
  n_points = len(insar_data)
  if not (0 <= pnt_idx < n_points):
    raise IndexError(
        f"pnt_idx={pnt_idx} is out of range for dataset with {n_points} points."
    )

  fig, (ax_map, ax_ts) = plt.subplots(
      1, 2, figsize=figsize, gridspec_kw={"width_ratios": [1, 2]}
  )

  # Left panel: all scatterers + selected point
  ax_map.plot(
      insar_data["pnt_lon"],
      insar_data["pnt_lat"],
      ".",
      label="InSAR Point Scatterers",
      markersize=3,
  )
  ax_map.plot(
      insar_data["pnt_lon"].iloc[pnt_idx],
      insar_data["pnt_lat"].iloc[pnt_idx],
      ".",
      color="tab:red",
      markersize=20,
      label=f"Selected point ({pnt_idx})",
  )
  ax_map.set_xlabel("Longitude")
  ax_map.set_ylabel("Latitude")
  ax_map.legend()

  # Right panel: displacement time series for selected point
  ax_ts.plot(dates, displacement_data.iloc[pnt_idx, :])
  ax_ts.set_ylabel("Displacement [m]")
  ax_ts.set_xlabel("Date")
  ax_ts.set_title(f"Point {pnt_idx} Displacement Time Series")
  ax_ts.grid(True, linestyle="--", alpha=0.3)

  fig.tight_layout()
  return fig, (ax_map, ax_ts)

