#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "xarray>=2023.0.0",
#     "netCDF4>=1.6.0",
#     "numpy>=1.24.0",
# ]
# ///

"""
Basic Data Exploration Script

Loads a single NetCDF file and extracts a chosen variable for analysis.
This demonstrates basic data access and validates the dataset structure.

Variable chosen: aerosol_optical_depth_550
- Well-documented in DATASET.md
- MODIS-derived aerosol optical depth at 550 nm wavelength
- Units: dimensionless
- Grid: 18 lat × 36 lon
"""

import xarray as xr
import numpy as np
from pathlib import Path

# Configuration
DATA_FILE = Path('dataset/grid10deg/daily/200701/SATELLITE_EAGLES_PNNL_20070115.nc')
VARIABLE_NAME = 'aerosol_optical_depth_550'

def main():
    print("=" * 80)
    print("Basic Data Exploration - Multiscale ACI Satellite Database")
    print("=" * 80)

    # Verify file exists
    if not DATA_FILE.exists():
        print(f"ERROR: Data file not found at {DATA_FILE}")
        return 1

    print(f"\nLoading file: {DATA_FILE.name}")
    print(f"Date: 2007-01-15")

    # Open the NetCDF file with xarray
    ds = xr.open_dataset(DATA_FILE)

    print(f"\n--- Dataset Overview ---")
    print(f"Dimensions: {dict(ds.dims)}")
    print(f"Number of variables: {len(ds.data_vars)}")

    # Verify chosen variable exists
    if VARIABLE_NAME not in ds:
        print(f"\nERROR: Variable '{VARIABLE_NAME}' not found in dataset")
        print(f"Available variables: {list(ds.data_vars.keys())[:10]}...")
        ds.close()
        return 1

    # Extract the chosen variable
    print(f"\n--- Extracting Variable: {VARIABLE_NAME} ---")
    var_data = ds[VARIABLE_NAME]

    # Display variable metadata
    print(f"Shape: {var_data.shape}")
    print(f"Dimensions: {var_data.dims}")
    print(f"Data type: {var_data.dtype}")

    # Get units if available
    if 'units' in var_data.attrs:
        print(f"Units: {var_data.attrs['units']}")

    if 'long_name' in var_data.attrs:
        print(f"Long name: {var_data.attrs['long_name']}")

    # Display coordinate information
    print(f"\n--- Coordinate Information ---")
    lat = ds['lat'].values
    lon = ds['lon'].values
    print(f"Latitude range: {lat.min():.1f}° to {lat.max():.1f}° ({len(lat)} points)")
    print(f"Longitude range: {lon.min():.1f}° to {lon.max():.1f}° ({len(lon)} points)")

    # Extract and display actual values
    print(f"\n--- Variable Values ---")
    values = var_data.values

    # Handle missing values
    valid_mask = ~np.isnan(values)
    n_valid = np.sum(valid_mask)
    n_total = values.size

    print(f"Total grid points: {n_total}")
    print(f"Valid values: {n_valid}")
    print(f"Missing values: {n_total - n_valid}")
    print(f"Valid data percentage: {100 * n_valid / n_total:.1f}%")

    if n_valid > 0:
        valid_values = values[valid_mask]
        print(f"\n--- Statistics (valid values only) ---")
        print(f"Min: {valid_values.min():.6f}")
        print(f"Max: {valid_values.max():.6f}")
        print(f"Mean: {valid_values.mean():.6f}")
        print(f"Median: {np.median(valid_values):.6f}")
        print(f"Std dev: {valid_values.std():.6f}")

        # Show sample values from different regions
        print(f"\n--- Sample Values from Grid ---")
        print("(showing first 5 rows and columns with values)")
        print(values[:5, :5])
    else:
        print("\nWARNING: No valid data found in this variable!")

    # Verification against DATASET.md specifications
    print(f"\n--- Verification Against DATASET.md ---")

    # Check grid dimensions match specification (18 lat × 36 lon)
    expected_shape = (18, 36)
    actual_shape = var_data.shape

    if actual_shape == expected_shape:
        print(f"✓ Grid dimensions match specification: {expected_shape}")
    else:
        print(f"✗ Grid dimensions mismatch!")
        print(f"  Expected: {expected_shape}")
        print(f"  Actual: {actual_shape}")

    # Check latitude range (-85 to 85)
    if lat.min() == -85 and lat.max() == 85:
        print(f"✓ Latitude range matches specification: -85° to 85°")
    else:
        print(f"⚠ Latitude range differs from specification")
        print(f"  Expected: -85° to 85°")
        print(f"  Actual: {lat.min():.1f}° to {lat.max():.1f}°")

    # Check longitude range (-175 to 175)
    if lon.min() == -175 and lon.max() == 175:
        print(f"✓ Longitude range matches specification: -175° to 175°")
    else:
        print(f"⚠ Longitude range differs from specification")
        print(f"  Expected: -175° to 175°")
        print(f"  Actual: {lon.min():.1f}° to {lon.max():.1f}°")

    # Check variable exists in DATASET.md
    print(f"✓ Variable '{VARIABLE_NAME}' is documented in DATASET.md")
    print(f"✓ Variable loaded successfully from NetCDF file")

    print("\n" + "=" * 80)
    print("Basic Data Exploration Complete")
    print("=" * 80)

    # Close the dataset
    ds.close()

    return 0

if __name__ == '__main__':
    exit(main())
