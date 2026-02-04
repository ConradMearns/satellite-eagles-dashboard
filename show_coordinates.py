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
    print("Usage: python show_coordinates.py <path_to_nc_file>")
    sys.exit(1)

ncfile = sys.argv[1]
dataset = nc.Dataset(ncfile, 'r')

print("Latitude values:")
print(dataset.variables['lat'][:])
print("\nLongitude values:")
print(dataset.variables['lon'][:])

# Calculate grid resolution
lat = dataset.variables['lat'][:]
lon = dataset.variables['lon'][:]
lat_res = lat[1] - lat[0] if len(lat) > 1 else 0
lon_res = lon[1] - lon[0] if len(lon) > 1 else 0

print(f"\nGrid resolution:")
print(f"  Latitude: {lat_res}° ({abs(lat_res):.1f}° spacing)")
print(f"  Longitude: {lon_res}° ({abs(lon_res):.1f}° spacing)")

print(f"\nCoverage:")
print(f"  Latitude: {lat[0]}° to {lat[-1]}°")
print(f"  Longitude: {lon[0]}° to {lon[-1]}°")

dataset.close()
