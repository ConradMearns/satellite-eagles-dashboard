#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "netCDF4>=1.6.0",
#     "numpy>=1.24.0",
# ]
# ///

import netCDF4 as nc
import sys

if len(sys.argv) < 2:
    print("Usage: python inspect_netcdf.py <path_to_nc_file>")
    sys.exit(1)

ncfile = sys.argv[1]
dataset = nc.Dataset(ncfile, 'r')

print("=" * 80)
print(f"NetCDF File: {ncfile}")
print("=" * 80)

# Global attributes
print("\n### GLOBAL ATTRIBUTES ###")
for attr in dataset.ncattrs():
    print(f"{attr}: {getattr(dataset, attr)}")

# Dimensions
print("\n### DIMENSIONS ###")
for dim_name, dim in dataset.dimensions.items():
    print(f"{dim_name}: {len(dim)} {'(UNLIMITED)' if dim.isunlimited() else ''}")

# Variables
print("\n### VARIABLES ###")
for var_name, var in dataset.variables.items():
    print(f"\n{var_name}:")
    print(f"  Dimensions: {var.dimensions}")
    print(f"  Shape: {var.shape}")
    print(f"  Type: {var.dtype}")

    # Variable attributes
    for attr in var.ncattrs():
        attr_val = getattr(var, attr)
        # Truncate long strings
        if isinstance(attr_val, str) and len(attr_val) > 100:
            attr_val = attr_val[:100] + "..."
        print(f"  {attr}: {attr_val}")

dataset.close()
