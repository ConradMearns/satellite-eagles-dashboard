#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "xarray>=2023.0.0",
#     "netCDF4>=1.6.0",
#     "numpy>=1.24.0",
#     "matplotlib>=3.7.0",
#     "dask>=2023.0.0",
# ]
# ///

"""
Time Series Visualization Script

Loads multiple daily NetCDF files and creates a time series plot
of a chosen variable over a date range.

Variable: aerosol_optical_depth_550
Date range: January 2007 (all available days)
"""

import xarray as xr
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from datetime import datetime

# Configuration
DATA_DIR = Path('dataset/grid10deg/daily/200701')
VARIABLE_NAME = 'aerosol_optical_depth_550'
OUTPUT_FILE = 'timeseries_aod550_jan2007.png'

def main():
    print("=" * 80)
    print("Time Series Visualization - Multiscale ACI Satellite Database")
    print("=" * 80)

    # Get all NetCDF files for January 2007
    nc_files = sorted(DATA_DIR.glob('SATELLITE_EAGLES_PNNL_*.nc'))

    if not nc_files:
        print(f"ERROR: No NetCDF files found in {DATA_DIR}")
        return 1

    print(f"\nFound {len(nc_files)} daily files in January 2007")
    print(f"First file: {nc_files[0].name}")
    print(f"Last file: {nc_files[-1].name}")

    # Load multiple files as a time series using xarray's open_mfdataset
    print(f"\nLoading files with xarray's open_mfdataset...")
    print("(This may take a moment...)")

    # Open all files and combine along a new time dimension
    ds = xr.open_mfdataset(
        nc_files,
        combine='nested',
        concat_dim='time',
        engine='netcdf4'
    )

    print(f"✓ Loaded {len(nc_files)} files successfully")

    # Verify variable exists
    if VARIABLE_NAME not in ds:
        print(f"\nERROR: Variable '{VARIABLE_NAME}' not found in dataset")
        ds.close()
        return 1

    # Extract the chosen variable for the date range
    print(f"\n--- Extracting Variable: {VARIABLE_NAME} ---")
    var_data = ds[VARIABLE_NAME]

    print(f"Shape: {var_data.shape}")
    print(f"Dimensions: {var_data.dims}")

    # Get variable metadata
    units = var_data.attrs.get('units', 'unknown')
    long_name = var_data.attrs.get('long_name', VARIABLE_NAME)

    print(f"Units: {units}")
    print(f"Long name: {long_name}")

    # Compute global mean for each day (averaging over all valid grid points)
    print(f"\n--- Computing Daily Global Mean ---")
    print("(Averaging over all valid lat/lon grid points per day)")

    # Handle missing values by using nanmean
    daily_mean = var_data.mean(dim=['lon', 'lat'], skipna=True)

    # Create time axis from filenames
    dates = []
    for nc_file in nc_files:
        # Extract date from filename: SATELLITE_EAGLES_PNNL_YYYYMMDD.nc
        date_str = nc_file.stem.split('_')[-1]
        dates.append(datetime.strptime(date_str, '%Y%m%d'))

    # Verify we have the right number of dates
    if len(dates) != len(daily_mean):
        print(f"WARNING: Date count ({len(dates)}) != data count ({len(daily_mean)})")

    # Display statistics
    print(f"\nTime series statistics:")
    print(f"  Number of days: {len(daily_mean)}")
    print(f"  Valid days: {np.sum(~np.isnan(daily_mean.values))}")
    print(f"  Missing days: {np.sum(np.isnan(daily_mean.values))}")

    valid_daily_mean = daily_mean.values[~np.isnan(daily_mean.values)]
    if len(valid_daily_mean) > 0:
        print(f"  Min daily mean: {valid_daily_mean.min():.6f}")
        print(f"  Max daily mean: {valid_daily_mean.max():.6f}")
        print(f"  Overall mean: {valid_daily_mean.mean():.6f}")
        print(f"  Std dev: {valid_daily_mean.std():.6f}")

    # Create the time series plot
    print(f"\n--- Creating Time Series Plot ---")

    fig, ax = plt.subplots(figsize=(12, 6))

    # Plot the data
    ax.plot(dates, daily_mean.values, marker='o', linestyle='-', linewidth=2, markersize=4)

    # Add axis labels with units from DATASET.md
    ax.set_xlabel('Date', fontsize=12, fontweight='bold')
    ylabel = f'{long_name}'
    if units and units != 'unknown':
        ylabel += f' ({units})'
    ax.set_ylabel(ylabel, fontsize=12, fontweight='bold')

    # Add plot title
    ax.set_title(
        f'Daily Global Mean {long_name}\nJanuary 2007',
        fontsize=14,
        fontweight='bold',
        pad=20
    )

    # Format the plot
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.tick_params(labelsize=10)

    # Rotate date labels for better readability
    plt.xticks(rotation=45, ha='right')

    # Adjust layout to prevent label cutoff
    plt.tight_layout()

    # Save plot to image file
    plt.savefig(OUTPUT_FILE, dpi=300, bbox_inches='tight')
    print(f"✓ Plot saved to: {OUTPUT_FILE}")

    # Also display some key insights
    print(f"\n--- Key Insights ---")

    # Find min and max days
    if len(valid_daily_mean) > 0:
        min_idx = np.nanargmin(daily_mean.values)
        max_idx = np.nanargmax(daily_mean.values)

        print(f"Lowest AOD day: {dates[min_idx].strftime('%Y-%m-%d')} (AOD = {daily_mean.values[min_idx]:.6f})")
        print(f"Highest AOD day: {dates[max_idx].strftime('%Y-%m-%d')} (AOD = {daily_mean.values[max_idx]:.6f})")

        # Calculate trend (simple)
        if len(valid_daily_mean) > 1:
            trend = (valid_daily_mean[-1] - valid_daily_mean[0]) / len(valid_daily_mean)
            print(f"Overall trend: {trend:.6f} per day")

    print("\n" + "=" * 80)
    print("Time Series Visualization Complete")
    print("=" * 80)

    # Close the dataset
    ds.close()

    return 0

if __name__ == '__main__':
    exit(main())
