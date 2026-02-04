# Implementation Plan

## Basic Data Exploration

- [x] Review DATASET.md to understand the NetCDF structure and available variables
- [x] Verify dataset files exist at expected path (dataset/grid10deg/daily/)
- [x] Extract at least one month from tar.gz archives if not already extracted
- [x] Choose a single variable from DATASET.md (140+ documented variables)
- [x] Write Python script to load NetCDF file using xarray or netCDF4
- [x] Extract the chosen variable for a single day
- [x] Print/display the value to stdout
- [x] Verify data loads correctly and matches DATASET.md specifications

## Time Series Visualization

- [x] Extend script to load multiple NetCDF files (one per day per DATASET.md)
- [x] Use xarray's open_mfdataset for time series (example in DATASET.md)
- [x] Extract chosen variable for date range (e.g., January 2007)
- [x] Add matplotlib dependency to script
- [x] Handle missing values (_FillValue or NaN per DATASET.md)
- [x] Create day-by-day time series plot
- [x] Add axis labels (date, variable name with units from DATASET.md)
- [x] Add plot title
- [x] Save plot to image file
- [x] Test visualization with full month of data

## CLI Tool for Variable Selection

- [x] Add argparse dependency for CLI parsing
- [x] Create argument parser with --variable flag
- [x] Add --start-date argument (format: YYYYMMDD per DATASET.md file naming)
- [x] Add --end-date argument (format: YYYYMMDD)
- [x] Create hardcoded list of available variables from DATASET.md (or reference DATASET.md in help)
- [x] Add --list-variables flag to display the 140+ documented variables
- [x] Implement variable name validation against DATASET.md variable list
- [x] Handle compositing regimes (_All, _Q06, _G18) for MODIS variables
- [x] Add clear error messages for invalid variable names or date formats
- [x] Refactor plotting code to use CLI arguments
- [x] Write --help documentation referencing DATASET.md
- [x] Test with multiple variables from different categories (cloud, aerosol, radiation)
- [x] Test with different date ranges
- [x] Test error handling with invalid inputs

## Map Visualization

- [x] Use lat/lon coordinates from DATASET.md (18×36 grid, 10° resolution)
- [x] Research map visualization libraries (folium, plotly, cartopy)
- [x] Select appropriate library for coarse grid visualization
- [x] Add map visualization library to dependencies
- [x] Extract lat/lon coordinate variables from NetCDF file
- [x] Extract variable values for single day (18×36 array)
- [x] Handle missing values (_FillValue) per DATASET.md
- [x] Create basic map instance covering -85° to 85° lat, -175° to 175° lon
- [x] Plot variable data at grid points (may be blocky due to 10° resolution)
- [x] Add color scale or markers representing data values
- [x] Add legend or colorbar with units from DATASET.md
- [x] Save map to HTML or image file
- [x] Test with single day showing clear spatial patterns
