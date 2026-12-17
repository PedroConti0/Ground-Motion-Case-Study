from pathlib import Path
import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def read_gnss_data(path=None):
  if path is None:
    path = Path(__file__).resolve().parent / "gnss_data.csv"
  return pd.read_csv(path)

def extract_dates_and_displacement(gnss_data, displacement_cols=("n", "e", "u")):
  dates = pd.to_datetime(gnss_data["dates"], format="%Y-%m-%d")
  displacement_data = gnss_data[list(displacement_cols)]

  # Elapsed days and years relative to the earliest timestamp in the dataset
  start_date = dates.min()
  days = (dates - start_date).dt.days
  years = days / 365.25

  return dates, displacement_data, years

def plot_points(gnss_data, ax=None, markersize=3, show=True):
  """Plot the locations of all GNSS point scatterers."""
  if ax is None:
    fig, ax = plt.subplots(figsize=(10, 10))
  else:
    fig = ax.figure

  ax.plot(
      gnss_data["pnt_lon"],
      gnss_data["pnt_lat"],
      ".",
      markersize=markersize,
      label="GNSS Point Scatterers",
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
    gnss_data, dates, displacement_data, pnt_idx=20, figsize=(15, 4)
):
  """Plot the spatial location and displacement time series for a given point index."""
  n_points = len(gnss_data)
  if not (0 <= pnt_idx < n_points):
    raise IndexError(
        f"pnt_idx={pnt_idx} is out of range for dataset with {n_points} points."
    )

  fig, (ax_map, ax_ts) = plt.subplots(
      1, 2, figsize=figsize, gridspec_kw={"width_ratios": [1, 2]}
  )

  # Left panel: all scatterers + selected point
  ax_map.plot(
      gnss_data["pnt_lon"],
      gnss_data["pnt_lat"],
      ".",
      label="GNSS Point Scatterers",
      markersize=3,
  )
  ax_map.plot(
      gnss_data["pnt_lon"].iloc[pnt_idx],
      gnss_data["pnt_lat"].iloc[pnt_idx],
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