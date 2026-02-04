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
CLI Tool for Variable Selection and Time Series Plotting

This tool allows you to specify which variable to analyze from the DATASET.md
and generate day-by-day time series plots for user-specified date ranges.

Examples:
    # List all available variables
    ./plot_variable.py --list-variables

    # Plot aerosol optical depth for January 2007
    ./plot_variable.py --variable aerosol_optical_depth_550 --start-date 20070101 --end-date 20070131

    # Plot cloud droplet concentration for first week of January 2007
    ./plot_variable.py --variable Cloud_Droplet_Concentration_All --start-date 20070101 --end-date 20070107
"""

import argparse
import sys
import xarray as xr
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from datetime import datetime, timedelta

# Data directory
DATA_DIR = Path('dataset/grid10deg/daily')

# Available variables from DATASET.md (140+ variables)
# Organized by category for easy reference
AVAILABLE_VARIABLES = {
    'Coordinate Variables': [
        'lat',
        'lon',
    ],
    'Static Fields': [
        'land_fraction',
    ],
    'Cloud Microphysics (MODIS) - All Regime': [
        'Cloud_Droplet_Concentration_All',
        'Cloud_Effective_Radius_All',
        'Cloud_Optical_Thickness_All',
        'Cloud_Water_Path_All',
        'Cloud_Water_Path_domain_All',
        'cloud_top_temperature_1km_All',
        'cloud_top_height_1km_All',
        'cloud_top_pressure_1km_All',
        'cloud_fraction_All',
    ],
    'Cloud Microphysics (MODIS) - Q06 Regime': [
        'Cloud_Droplet_Concentration_Q06',
        'Cloud_Effective_Radius_Q06',
        'Cloud_Optical_Thickness_Q06',
        'Cloud_Water_Path_Q06',
        'Cloud_Water_Path_domain_Q06',
        'cloud_top_temperature_1km_Q06',
        'cloud_top_height_1km_Q06',
        'cloud_top_pressure_1km_Q06',
        'cloud_fraction_Q06',
    ],
    'Cloud Microphysics (MODIS) - G18 Regime': [
        'Cloud_Droplet_Concentration_G18',
        'Cloud_Effective_Radius_G18',
        'Cloud_Optical_Thickness_G18',
        'Cloud_Water_Path_G18',
        'Cloud_Water_Path_domain_G18',
        'cloud_top_temperature_1km_G18',
        'cloud_top_height_1km_G18',
        'cloud_top_pressure_1km_G18',
        'cloud_fraction_G18',
    ],
    'Pixel Counts': [
        'All_pixel_count',
        'All_liq_count',
        'All_ice_count',
        'All',
        'Q06',
        'G18',
    ],
    'Aerosol Optical Depth (MODIS)': [
        'aerosol_optical_depth_465',
        'aerosol_optical_depth_550',
        'aerosol_optical_depth_667',
        'aerosol_optical_depth_865',
    ],
    'Sea Surface & Thermodynamics': [
        'sst',
        'eis',
        'lts',
        'Tadv',
        'ws10',
        'omega500',
        'omega700',
        'rh700',
        'rh850',
        'tqv',
        'LH',
        'SH',
        'PBLH',
        'PBLTOP',
        'ZLCL',
        'rhAbovePBL',
        'QvAbovePBL',
        'PBLp',
        'omegaE',
        'PRECTOTCORR',
        'SO4_910',
    ],
    'MERRA Instantaneous Fields': [
        'MERRAinst_sst',
        'MERRAinst_eis',
        'MERRAinst_lts',
        'MERRAinst_Tadv',
        'MERRAinst_ws10',
        'MERRAinst_omega500',
        'MERRAinst_omega700',
        'MERRAinst_rh700',
        'MERRAinst_rh850',
        'MERRAinst_tqv',
        'MERRAinst_LH',
        'MERRAinst_SH',
        'MERRAinst_PBLH',
        'MERRAinst_PBLTOP',
        'MERRAinst_ZLCL',
        'MERRAinst_rhAbovePBL',
        'MERRAinst_QvAbovePBL',
        'MERRAinst_PBLp',
        'MERRAinst_omegaE',
        'MERRAinst_PRECTOTCORR',
        'MERRAinst_SO4_910',
    ],
    'ERA Instantaneous Fields': [
        'ERAinst_sst',
        'ERAinst_eis',
        'ERAinst_lts',
        'ERAinst_Tadv',
        'ERAinst_ws10',
        'ERAinst_omega500',
        'ERAinst_omega700',
        'ERAinst_rh700',
        'ERAinst_rh850',
        'ERAinst_tqv',
        'ERAinst_LH',
        'ERAinst_SH',
        'ERAinst_PBLH',
        'ERAinst_PBLTOP',
        'ERAinst_ZLCL',
        'ERAinst_rhAbovePBL',
        'ERAinst_QvAbovePBL',
        'ERAinst_PBLp',
        'ERAinst_omegaE',
        'ERAinst_PRECTOTCORR',
        'ERAinst_SO4_910',
    ],
    'AMSR-E Retrievals': [
        'amsr_cwp',
        'amsr_rwp',
        'amsr_sp',
        'amsrv2_cwp',
        'amsrv2_iwp',
        'amsrv2_rwp',
        'amsrv2_sp',
        'amsrv2_tcv',
    ],
    'CERES Radiation & Cloud Fractions': [
        'ceres_toa_swdn',
        'ceres_toa_swup',
        'ceres_toa_lwup',
        'ceres_cf_clear',
        'ceres_cf_low',
        'ceres_cf_high',
        'ceres_cf_multi',
        'ceres_Acld',
        'ceres_Aall',
    ],
    'IMERG Precipitation': [
        'imerg_sp',
    ],
}

def list_variables():
    """Display all available variables organized by category."""
    print("=" * 80)
    print("Available Variables from DATASET.md")
    print("=" * 80)
    print()

    total_count = 0
    for category, variables in AVAILABLE_VARIABLES.items():
        print(f"{category}:")
        for var in variables:
            print(f"  - {var}")
            total_count += 1
        print()

    print(f"Total: {total_count} variables")
    print()
    print("Note: Use the exact variable name with --variable flag")
    print("Example: ./plot_variable.py --variable aerosol_optical_depth_550 --start-date 20070101 --end-date 20070131")

def validate_variable(variable_name):
    """Validate that the variable name exists in DATASET.md."""
    all_vars = []
    for vars_list in AVAILABLE_VARIABLES.values():
        all_vars.extend(vars_list)

    if variable_name not in all_vars:
        print(f"ERROR: Variable '{variable_name}' not found in DATASET.md")
        print()
        print("Did you mean one of these?")

        # Find similar variable names (case-insensitive partial match)
        matches = [v for v in all_vars if variable_name.lower() in v.lower()]
        if matches:
            for match in matches[:10]:  # Show up to 10 matches
                print(f"  - {match}")
        else:
            print("  No similar variable names found.")

        print()
        print("Use --list-variables to see all available variables.")
        return False

    return True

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

def get_files_for_date_range(start_date, end_date):
    """Get list of NetCDF files for the specified date range."""
    files = []
    current_date = start_date

    while current_date <= end_date:
        year_month = current_date.strftime('%Y%m')
        date_str = current_date.strftime('%Y%m%d')

        # Check if the file exists
        file_path = DATA_DIR / year_month / f'SATELLITE_EAGLES_PNNL_{date_str}.nc'

        if file_path.exists():
            files.append(file_path)
        else:
            # Check if month needs to be extracted from tar.gz
            tar_file = DATA_DIR / f'{year_month}.tar.gz'
            if tar_file.exists() and not (DATA_DIR / year_month).exists():
                print(f"ERROR: Data for {year_month} is archived in {tar_file}")
                print(f"Please extract it first:")
                print(f"  tar -xzf {tar_file} -C {DATA_DIR}")
                return None

            print(f"WARNING: File not found: {file_path.name}")

        current_date += timedelta(days=1)

    if not files:
        print("ERROR: No data files found for the specified date range")
        return None

    return sorted(files)

def plot_timeseries(variable_name, files, output_file):
    """Create time series plot for the specified variable."""
    print(f"\nLoading {len(files)} files...")

    # Open all files and combine
    ds = xr.open_mfdataset(
        files,
        combine='nested',
        concat_dim='time',
        engine='netcdf4'
    )

    # Verify variable exists in the dataset
    if variable_name not in ds:
        print(f"ERROR: Variable '{variable_name}' not found in NetCDF files")
        print(f"Available variables in files: {list(ds.data_vars.keys())[:20]}...")
        ds.close()
        return False

    print(f"✓ Files loaded successfully")

    # Extract variable
    var_data = ds[variable_name]

    # Get metadata
    units = var_data.attrs.get('units', 'unknown')
    long_name = var_data.attrs.get('long_name', variable_name)

    print(f"\nVariable: {long_name}")
    print(f"Units: {units}")
    print(f"Shape: {var_data.shape}")

    # Compute global mean for each day
    print("\nComputing daily global mean (averaging over all valid grid points)...")
    daily_mean = var_data.mean(dim=['lon', 'lat'], skipna=True)

    # Create dates from filenames
    dates = []
    for file_path in files:
        date_str = file_path.stem.split('_')[-1]
        dates.append(datetime.strptime(date_str, '%Y%m%d'))

    # Statistics
    valid_data = daily_mean.values[~np.isnan(daily_mean.values)]
    print(f"Valid days: {len(valid_data)} / {len(daily_mean)}")

    if len(valid_data) > 0:
        print(f"Min: {valid_data.min():.6f}")
        print(f"Max: {valid_data.max():.6f}")
        print(f"Mean: {valid_data.mean():.6f}")

    # Create plot
    print(f"\nCreating time series plot...")
    fig, ax = plt.subplots(figsize=(12, 6))

    ax.plot(dates, daily_mean.values, marker='o', linestyle='-', linewidth=2, markersize=4)

    # Labels
    ax.set_xlabel('Date', fontsize=12, fontweight='bold')
    ylabel = f'{long_name}'
    if units and units != 'unknown':
        ylabel += f' ({units})'
    ax.set_ylabel(ylabel, fontsize=12, fontweight='bold')

    # Title with date range
    date_range_str = f"{dates[0].strftime('%Y-%m-%d')} to {dates[-1].strftime('%Y-%m-%d')}"
    ax.set_title(
        f'Daily Global Mean: {long_name}\n{date_range_str}',
        fontsize=14,
        fontweight='bold',
        pad=20
    )

    ax.grid(True, alpha=0.3, linestyle='--')
    ax.tick_params(labelsize=10)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()

    # Save plot
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"✓ Plot saved to: {output_file}")

    ds.close()
    return True

def main():
    parser = argparse.ArgumentParser(
        description='Plot time series of variables from Multiscale ACI Satellite Database',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --list-variables
  %(prog)s --variable aerosol_optical_depth_550 --start-date 20070101 --end-date 20070131
  %(prog)s --variable Cloud_Droplet_Concentration_All --start-date 20070101 --end-date 20070107

For full documentation, see DATASET.md
        """
    )

    parser.add_argument(
        '--list-variables',
        action='store_true',
        help='Display all 140+ available variables from DATASET.md'
    )

    parser.add_argument(
        '--variable',
        type=str,
        help='Variable name to plot (exact match from DATASET.md)'
    )

    parser.add_argument(
        '--start-date',
        type=str,
        help='Start date in YYYYMMDD format (e.g., 20070101)'
    )

    parser.add_argument(
        '--end-date',
        type=str,
        help='End date in YYYYMMDD format (e.g., 20070131)'
    )

    parser.add_argument(
        '--output',
        type=str,
        help='Output filename for plot (default: timeseries_<variable>_<dates>.png)'
    )

    args = parser.parse_args()

    # Handle --list-variables
    if args.list_variables:
        list_variables()
        return 0

    # Validate required arguments
    if not args.variable:
        parser.error('--variable is required (or use --list-variables to see options)')

    if not args.start_date:
        parser.error('--start-date is required (format: YYYYMMDD)')

    if not args.end_date:
        parser.error('--end-date is required (format: YYYYMMDD)')

    # Validate variable name
    if not validate_variable(args.variable):
        return 1

    # Validate dates
    start_date = validate_date(args.start_date)
    if not start_date:
        return 1

    end_date = validate_date(args.end_date)
    if not end_date:
        return 1

    if start_date > end_date:
        print("ERROR: start-date must be before or equal to end-date")
        return 1

    print("=" * 80)
    print("Time Series Plot Generator")
    print("=" * 80)
    print(f"\nVariable: {args.variable}")
    print(f"Date range: {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}")
    print(f"Duration: {(end_date - start_date).days + 1} days")

    # Get files for date range
    files = get_files_for_date_range(start_date, end_date)
    if not files:
        return 1

    print(f"Found {len(files)} data files")

    # Generate output filename if not specified
    if args.output:
        output_file = args.output
    else:
        output_file = f"timeseries_{args.variable}_{args.start_date}_{args.end_date}.png"

    # Create the plot
    success = plot_timeseries(args.variable, files, output_file)

    if success:
        print("\n" + "=" * 80)
        print("Complete!")
        print("=" * 80)
        return 0
    else:
        return 1

if __name__ == '__main__':
    sys.exit(main())
