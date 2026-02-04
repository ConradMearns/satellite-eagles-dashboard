#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "xarray>=2023.0.0",
#     "netCDF4>=1.6.0",
#     "numpy>=1.24.0",
#     "matplotlib>=3.7.0",
#     "cartopy>=0.22.0",
# ]
# ///

"""
Map Visualization Script

Creates geographic visualizations of variables from the NetCDF dataset
on the 18×36 global grid (10° resolution).

Uses cartopy for map projections and matplotlib for plotting.

Examples:
    # Visualize aerosol optical depth for a single day
    ./visualize_map.py --variable aerosol_optical_depth_550 --date 20070115

    # Visualize cloud droplet concentration
    ./visualize_map.py --variable Cloud_Droplet_Concentration_All --date 20070120
"""

import argparse
import sys
import xarray as xr
import numpy as np
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature
from pathlib import Path
from datetime import datetime

# Data directory
DATA_DIR = Path('dataset/grid10deg/daily')

def validate_date(date_str):
    """Validate date format (YYYYMMDD)."""
    if not date_str.isdigit() or len(date_str) != 8:
        print(f"ERROR: Invalid date format '{date_str}'")
        print("Expected format: YYYYMMDD (e.g., 20070101 for January 1, 2007)")
        return None

    try:
        date_obj = datetime.strptime(date_str, '%Y%m%d')
        return date_obj
    except ValueError as e:
        print(f"ERROR: Invalid date '{date_str}': {e}")
        return None

def get_file_for_date(date):
    """Get NetCDF file path for the specified date."""
    year_month = date.strftime('%Y%m')
    date_str = date.strftime('%Y%m%d')

    file_path = DATA_DIR / year_month / f'SATELLITE_EAGLES_PNNL_{date_str}.nc'

    if file_path.exists():
        return file_path

    # Check if month needs to be extracted from tar.gz
    tar_file = DATA_DIR / f'{year_month}.tar.gz'
    if tar_file.exists() and not (DATA_DIR / year_month).exists():
        print(f"ERROR: Data for {year_month} is archived in {tar_file}")
        print(f"Please extract it first:")
        print(f"  tar -xzf {tar_file} -C {DATA_DIR}")
        return None

    print(f"ERROR: File not found: {file_path}")
    return None

def create_map(variable_name, date, output_file):
    """Create geographic map visualization for the specified variable and date."""

    # Get file for the date
    file_path = get_file_for_date(date)
    if not file_path:
        return False

    print(f"\nLoading file: {file_path.name}")

    # Open the NetCDF file
    ds = xr.open_dataset(file_path)

    # Verify variable exists
    if variable_name not in ds:
        print(f"ERROR: Variable '{variable_name}' not found in NetCDF file")
        print(f"Available variables: {list(ds.data_vars.keys())[:20]}...")
        ds.close()
        return False

    # Extract lat/lon coordinate variables from DATASET.md
    print("\n--- Extracting Coordinates ---")
    lat = ds['lat'].values
    lon = ds['lon'].values

    print(f"Latitude: {lat.min():.1f}° to {lat.max():.1f}° ({len(lat)} points)")
    print(f"Longitude: {lon.min():.1f}° to {lon.max():.1f}° ({len(lon)} points)")
    print(f"Grid resolution: 10° × 10° (18×36 grid)")

    # Verify grid specifications from DATASET.md
    assert len(lat) == 18, f"Expected 18 latitude points, got {len(lat)}"
    assert len(lon) == 36, f"Expected 36 longitude points, got {len(lon)}"
    assert lat.min() == -85 and lat.max() == 85, "Latitude range should be -85° to 85°"
    assert lon.min() == -175 and lon.max() == 175, "Longitude range should be -175° to 175°"

    # Extract variable values for single day (18×36 array)
    print(f"\n--- Extracting Variable: {variable_name} ---")
    var_data = ds[variable_name]

    # Get metadata
    units = var_data.attrs.get('units', 'unknown')
    long_name = var_data.attrs.get('long_name', variable_name)

    print(f"Long name: {long_name}")
    print(f"Units: {units}")
    print(f"Shape: {var_data.shape}")

    # Get values and handle missing values (_FillValue) per DATASET.md
    values = var_data.values

    # Handle different dimension orders (could be lat×lon or lon×lat)
    if values.shape == (36, 18):
        # Data is lon × lat, transpose to lat × lon for easier plotting
        values = values.T
        print(f"Transposed data from (lon, lat) to (lat, lon): {values.shape}")

    # Statistics on valid data
    valid_mask = ~np.isnan(values)
    n_valid = np.sum(valid_mask)
    n_total = values.size

    print(f"\n--- Data Quality ---")
    print(f"Total grid points: {n_total}")
    print(f"Valid values: {n_valid}")
    print(f"Missing values: {n_total - n_valid}")
    print(f"Valid data percentage: {100 * n_valid / n_total:.1f}%")

    if n_valid > 0:
        valid_values = values[valid_mask]
        print(f"\nValue range: {valid_values.min():.6f} to {valid_values.max():.6f}")
        print(f"Mean: {valid_values.mean():.6f}")
        print(f"Median: {np.median(valid_values):.6f}")

    # Create the map visualization
    print(f"\n--- Creating Map Visualization ---")

    # Create figure with PlateCarree projection (simple lat/lon grid)
    fig = plt.figure(figsize=(14, 8))
    ax = plt.axes(projection=ccrs.PlateCarree())

    # Create basic map instance covering -85° to 85° lat, -175° to 175° lon
    ax.set_extent([-180, 180, -90, 90], crs=ccrs.PlateCarree())

    # Add geographic features
    ax.add_feature(cfeature.COASTLINE, linewidth=0.5, edgecolor='black')
    ax.add_feature(cfeature.BORDERS, linewidth=0.3, edgecolor='gray', alpha=0.5)
    ax.add_feature(cfeature.LAND, facecolor='lightgray', alpha=0.3)
    ax.add_feature(cfeature.OCEAN, facecolor='lightblue', alpha=0.2)

    # Add gridlines
    gl = ax.gridlines(draw_labels=True, linewidth=0.5, color='gray', alpha=0.5, linestyle='--')
    gl.top_labels = False
    gl.right_labels = False

    # Plot variable data at grid points using pcolormesh
    # Note: Grid will be blocky due to 10° resolution as documented in DATASET.md
    print("Plotting data with pcolormesh...")

    # For pcolormesh, we need cell boundaries
    # The grid points are centers, so we create boundaries halfway between points
    lat_edges = np.concatenate([
        [lat[0] - 5],  # Lower edge of first cell
        (lat[:-1] + lat[1:]) / 2,  # Midpoints between cells
        [lat[-1] + 5]  # Upper edge of last cell
    ])

    lon_edges = np.concatenate([
        [lon[0] - 5],
        (lon[:-1] + lon[1:]) / 2,
        [lon[-1] + 5]
    ])

    # Create mesh grid for boundaries
    lon_mesh, lat_mesh = np.meshgrid(lon_edges, lat_edges)

    # Plot with color scale
    # Use a colormap that handles missing data well
    cmap = plt.cm.viridis
    cmap.set_bad(color='white', alpha=0.0)  # Make NaN values transparent

    mesh = ax.pcolormesh(
        lon_mesh,
        lat_mesh,
        values,
        cmap=cmap,
        transform=ccrs.PlateCarree(),
        shading='flat'
    )

    # Add colorbar with units from DATASET.md
    label = f'{long_name}'
    if units and units != 'unknown':
        label += f' ({units})'

    cbar = plt.colorbar(
        mesh,
        ax=ax,
        orientation='horizontal',
        pad=0.05,
        shrink=0.8,
        label=label
    )
    cbar.ax.tick_params(labelsize=10)

    # Add title with date
    date_str = date.strftime('%Y-%m-%d')
    ax.set_title(
        f'{long_name}\n{date_str}',
        fontsize=14,
        fontweight='bold',
        pad=20
    )

    # Adjust layout
    plt.tight_layout()

    # Save map to image file
    print(f"Saving map to {output_file}...")
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"✓ Map saved to: {output_file}")

    # Close dataset
    ds.close()

    return True

def main():
    parser = argparse.ArgumentParser(
        description='Create geographic map visualizations of variables from the NetCDF dataset',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --variable aerosol_optical_depth_550 --date 20070115
  %(prog)s --variable Cloud_Droplet_Concentration_All --date 20070120
  %(prog)s --variable sst --date 20070105 --output sst_map.png

Notes:
  - Grid is coarse (10° resolution) so visualization will be blocky
  - Coverage is near-global: -85° to 85° latitude, -175° to 175° longitude
  - Missing values (_FillValue or NaN) are shown as transparent
        """
    )

    parser.add_argument(
        '--variable',
        type=str,
        required=True,
        help='Variable name to visualize (must exist in NetCDF file)'
    )

    parser.add_argument(
        '--date',
        type=str,
        required=True,
        help='Date in YYYYMMDD format (e.g., 20070115)'
    )

    parser.add_argument(
        '--output',
        type=str,
        help='Output filename for map (default: map_<variable>_<date>.png)'
    )

    args = parser.parse_args()

    # Validate date
    date = validate_date(args.date)
    if not date:
        return 1

    print("=" * 80)
    print("Geographic Map Visualization")
    print("=" * 80)
    print(f"\nVariable: {args.variable}")
    print(f"Date: {date.strftime('%Y-%m-%d')}")

    # Generate output filename if not specified
    if args.output:
        output_file = args.output
    else:
        output_file = f"map_{args.variable}_{args.date}.png"

    # Create the map
    success = create_map(args.variable, date, output_file)

    if success:
        print("\n" + "=" * 80)
        print("Complete!")
        print("=" * 80)
        print(f"\nNote: The visualization shows a coarse 10° resolution grid")
        print(f"covering near-global extent (-85° to 85° lat, -175° to 175° lon)")
        return 0
    else:
        return 1

if __name__ == '__main__':
    sys.exit(main())
