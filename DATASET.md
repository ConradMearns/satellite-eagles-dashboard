# Multiscale ACI Satellite Database (10 Degree Resolution)

**Source:** Pacific Northwest National Laboratory (PNNL)
**DOI/Dataset ID:** 34346
**Origin:** U.S. Department of Energy

---

## Abstract

This NetCDF dataset comprises atmospheric and surface parameters on an 18 × 36 latitude-longitude grid. It integrates core geophysical fields including land fraction, aerosol optical depth at four wavelengths (465, 550, 667, 865 nm), sea surface temperature, and various thermodynamic/dynamic quantities from MERRA and ERA reanalysis products as daily and instantaneous values.

The dataset emphasizes MODIS-retrieved cloud microphysical properties, featuring cloud droplet concentration, effective radius, optical thickness, and liquid water path across three compositing regimes. It incorporates satellite data from AMSR-E (cloud water, rain water, precipitation) and CERES (radiative fluxes, cloud fractions, albedo).

The dataset is designed to evaluate aerosol-cloud interactions in warm clouds, with complementary satellite and reanalysis fields co-located and time-matched to the same instantaneous MODIS observations.

---

## What Is This Data? (Explained Simply)

Imagine you're looking at Earth from space and want to understand how tiny particles in the air (called aerosols) affect clouds and weather. This dataset is like a giant collection of satellite photos and measurements that scientists took from space.

Here's what they measured:

**Clouds:** How big the water droplets in clouds are, how thick the clouds are, and how much water they contain. Think of it like measuring whether a cloud is fluffy like cotton candy or thick like a gray blanket.

**Tiny Particles (Aerosols):** Small bits of dust, pollution, and other particles floating in the air. Scientists measured how much of these particles are blocking sunlight at different colors of light.

**Weather Information:** Temperature of the ocean's surface, how the air moves, and whether you're looking at land or water.

**Energy from the Sun:** How much sunlight bounces off clouds and Earth, and how much heat is coming and going.

All these measurements are organized into a grid that divides Earth into boxes (18 rows and 36 columns), and scientists took these measurements every day. The goal is to understand how pollution and dust in the air change the way clouds form and how that affects our weather and climate.

---

## Data Sources

- **MODIS:** Satellite instrument for cloud properties
- **MERRA & ERA:** Computer models that combine lots of weather data
- **AMSR-E:** Satellite for measuring rain and water in clouds
- **CERES:** Satellite for measuring energy from the sun

## Format

NetCDF format, available as TAR archive via Globus

---

## Data Structure

### Directory Organization

```
dataset/grid10deg/daily/
├── 200701/                           # January 2007 (extracted)
│   ├── SATELLITE_EAGLES_PNNL_20070101.nc
│   ├── SATELLITE_EAGLES_PNNL_20070102.nc
│   └── ...
├── 200701.tar.gz                     # Compressed monthly archives
├── 200702.tar.gz
└── ...
```

**File naming convention:** `SATELLITE_EAGLES_PNNL_YYYYMMDD.nc`
- One NetCDF file per day
- Monthly archives in `.tar.gz` format

### Grid Specification

- **Dimensions:** 18 latitude × 36 longitude
- **Resolution:** 10° × 10°
- **Latitude range:** -85° to 85° (in 10° increments)
- **Longitude range:** -175° to 175° (in 10° increments)
- **Grid type:** Regular latitude-longitude grid
- **Coverage:** Near-global (excludes polar regions beyond ±85°)

### Variables Overview

Each daily NetCDF file contains approximately 140+ variables organized into these categories:

#### 1. Coordinate Variables
- `lat` (18): Latitude in degrees north
- `lon` (36): Longitude in degrees east

#### 2. Static Fields
- `land_fraction`: Fraction of each grid box designated as land

#### 3. Cloud Microphysics (MODIS) - Three Compositing Regimes
Available for three composites: **All**, **Q06**, **G18**

**Cloud Properties:**
- `Cloud_Droplet_Concentration_*`: Droplet number concentration (cm⁻³)
- `Cloud_Effective_Radius_*`: Effective radius at 2.1 μm (μm)
- `Cloud_Optical_Thickness_*`: Optical thickness at 2.1 μm (dimensionless)
- `Cloud_Water_Path_*`: Liquid water path (g/m²)
- `Cloud_Water_Path_domain_*`: Domain-mean liquid water path (g/m²)

**Cloud Top Properties:**
- `cloud_top_temperature_1km_*`: Cloud top temperature (K)
- `cloud_top_height_1km_*`: Cloud top height (km)
- `cloud_top_pressure_1km_*`: Cloud top pressure (hPa)
- `cloud_fraction_*`: Total-sky cloud cover fraction

**Pixel Counts:**
- `All_pixel_count`, `All_liq_count`, `All_ice_count`: Total, liquid, and ice pixel counts
- `All`, `Q06`, `G18`: Counts per composite regime

#### 4. Aerosol Optical Depth (MODIS)
- `aerosol_optical_depth_465`: AOD at 465 nm
- `aerosol_optical_depth_550`: AOD at 550 nm
- `aerosol_optical_depth_667`: AOD at 667 nm
- `aerosol_optical_depth_865`: AOD at 865 nm

#### 5. Atmospheric & Surface Fields
Available as **daily-mean** (no prefix) and **instantaneous** values:
- **MERRA instantaneous:** Prefix `MERRAinst_*`
- **ERA instantaneous:** Prefix `ERAinst_*`

**Key Variables:**
- `sst`: Sea surface temperature (K)
- `eis`: Estimated inversion strength (K)
- `lts`: Lower tropospheric stability (K)
- `Tadv`: Horizontal temperature advection (K/hr/rad)
- `ws10`: Wind speed at 10 m (m/s)
- `omega500`, `omega700`: Subsidence rates at 500/700 hPa (Pa/s)
- `rh700`, `rh850`: Relative humidity at 700/850 hPa
- `tqv`: Total precipitable water vapor (kg/m²)
- `LH`, `SH`: Latent and sensible heat flux (W/m²)
- `PBLH`: Planetary boundary layer height (m)
- `PBLTOP`: PBL top pressure (Pa)
- `ZLCL`: Lifting condensation level (m)
- `rhAbovePBL`, `QvAbovePBL`: RH and specific humidity above PBL
- `PBLp`: PBL top pressure tendency (Pa/hr)
- `omegaE`: Entrainment rate at PBL top (Pa/hr or m/hr)
- `PRECTOTCORR`: Total precipitation (mm/hr)
- `SO4_910`: Sulfate aerosol concentration at 910 hPa (g/cm³)

#### 6. AMSR-E Retrievals
- `amsr_cwp`: Cloud water path (g/m²)
- `amsr_rwp`: Rain water path (g/m²)
- `amsr_sp`: Surface precipitation rate (mm/hr)
- `amsrv2_*`: Version 2 retrievals (cwp, iwp, rwp, sp, tcv)

#### 7. CERES Radiation & Cloud Fractions
- `ceres_toa_swdn`: TOA incoming shortwave flux (W/m²)
- `ceres_toa_swup`: TOA outgoing shortwave flux (W/m²)
- `ceres_toa_lwup`: TOA outgoing longwave flux (W/m²)
- `ceres_cf_clear`: Clear-sky fraction
- `ceres_cf_low`, `ceres_cf_high`, `ceres_cf_multi`: Cloud fractions
- `ceres_Acld`: Cloud albedo
- `ceres_Aall`: Planetary albedo

#### 8. IMERG Precipitation
- `imerg_sp`: Daily-mean calibrated surface precipitation (mm/hr)

---

## How to Use This Data

### Reading NetCDF Files with Python

#### Basic Example (netCDF4)

```python
#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "netCDF4>=1.6.0",
#     "numpy>=1.24.0",
# ]
# ///

import netCDF4 as nc
import numpy as np

# Open the NetCDF file
dataset = nc.Dataset('dataset/grid10deg/daily/200701/SATELLITE_EAGLES_PNNL_20070115.nc', 'r')

# Access coordinate arrays
lat = dataset.variables['lat'][:]
lon = dataset.variables['lon'][:]

# Read a variable
cloud_droplet_conc = dataset.variables['Cloud_Droplet_Concentration_All'][:]
aerosol_550 = dataset.variables['aerosol_optical_depth_550'][:]
sst = dataset.variables['sst'][:]

# Print variable metadata
print(f"Cloud droplet concentration units: {dataset.variables['Cloud_Droplet_Concentration_All'].units}")
print(f"Shape: {cloud_droplet_conc.shape}")  # (36, 18)

# Close the file
dataset.close()
```

#### Advanced Example (xarray - recommended)

```python
#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "xarray>=2023.0.0",
#     "netCDF4>=1.6.0",
#     "numpy>=1.24.0",
# ]
# ///

import xarray as xr
import numpy as np

# Open with xarray for easier manipulation
ds = xr.open_dataset('dataset/grid10deg/daily/200701/SATELLITE_EAGLES_PNNL_20070115.nc')

# Access variables as xarray DataArrays (with coordinates attached)
cloud_droplets = ds['Cloud_Droplet_Concentration_All']
aod_550 = ds['aerosol_optical_depth_550']

# Select specific grid points
value_at_point = cloud_droplets.sel(lat=35, lon=-125, method='nearest')

# Compute statistics
global_mean_aod = aod_550.mean()
ocean_mean = aod_550.where(ds['land_fraction'] < 0.5).mean()

# Plot (requires matplotlib)
import matplotlib.pyplot as plt
aod_550.plot()
plt.title('Aerosol Optical Depth at 550 nm - 2007-01-15')
plt.savefig('aod_map.png')

ds.close()
```

#### Loading Multiple Days

```python
#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "xarray>=2023.0.0",
#     "netCDF4>=1.6.0",
#     "numpy>=1.24.0",
# ]
# ///

import xarray as xr
from pathlib import Path

# Load all files from January 2007
data_dir = Path('dataset/grid10deg/daily/200701')
files = sorted(data_dir.glob('SATELLITE_EAGLES_PNNL_*.nc'))

# Open multiple files as a time series
ds = xr.open_mfdataset(files, combine='nested', concat_dim='time')

# Now you can analyze temporal evolution
monthly_mean_aod = ds['aerosol_optical_depth_550'].mean(dim='time')
```

### Extracting Compressed Archives

```bash
# Extract a specific month
tar -xzf dataset/grid10deg/daily/200702.tar.gz -C dataset/grid10deg/daily/

# Extract all months
cd dataset/grid10deg/daily
for archive in *.tar.gz; do
    tar -xzf "$archive"
done
```

### Understanding the Compositing Regimes

The MODIS cloud properties are provided for three composites:

- **All:** All valid cloud retrievals in the grid box
- **Q06:** Subset filtered by specific quality criteria
- **G18:** Alternative quality-filtered subset

Use the `*_count` variables to determine data availability for each regime.

---

## Common Analysis Tasks

### 1. Aerosol-Cloud Interaction Studies

Relate aerosol loading to cloud properties:

```python
import xarray as xr
import matplotlib.pyplot as plt

ds = xr.open_dataset('dataset/grid10deg/daily/200701/SATELLITE_EAGLES_PNNL_20070115.nc')

# Extract variables for ocean regions only
ocean_mask = ds['land_fraction'] < 0.1
aod = ds['aerosol_optical_depth_550'].where(ocean_mask)
nd = ds['Cloud_Droplet_Concentration_All'].where(ocean_mask)

# Create scatter plot
plt.scatter(aod.values.flatten(), nd.values.flatten(), alpha=0.5)
plt.xlabel('Aerosol Optical Depth (550 nm)')
plt.ylabel('Cloud Droplet Concentration (cm⁻³)')
plt.title('Aerosol-Cloud Interaction - Ocean Only')
plt.savefig('aci_scatter.png')
```

### 2. Compare Daily-Mean vs Instantaneous Fields

```python
# Compare MERRA daily-mean vs instantaneous SST
daily_sst = ds['sst']
instant_sst = ds['MERRAinst_sst']

difference = instant_sst - daily_sst
print(f"Mean difference: {difference.mean().values:.2f} K")
```

### 3. Regional Analysis

```python
# Extract a region (e.g., North Atlantic: 25-45°N, -75°--25°E)
region = ds.sel(lat=slice(25, 45), lon=slice(-75, -25))

# Compute regional mean AOD
regional_aod = region['aerosol_optical_depth_550'].mean()
print(f"North Atlantic mean AOD: {regional_aod.values:.3f}")
```

---

## Data Quality Notes

- **Missing values:** NetCDF standard `_FillValue` or NaN for missing/invalid data
- **Count variables:** Use `All_pixel_count`, `*_count` variables to assess data availability
- **Land/ocean separation:** Use `land_fraction` to filter by surface type
- **Instantaneous vs daily-mean:** Three versions of many variables (no prefix, `MERRAinst_*`, `ERAinst_*`)

---

## Quick Reference

| **Category** | **Example Variables** | **Source** |
|--------------|----------------------|------------|
| Cloud microphysics | `Cloud_Droplet_Concentration_All`, `Cloud_Effective_Radius_All` | MODIS |
| Aerosols | `aerosol_optical_depth_550` | MODIS |
| Radiation | `ceres_toa_swup`, `ceres_Aall` | CERES |
| Precipitation | `amsr_sp`, `imerg_sp` | AMSR-E, IMERG |
| Thermodynamics | `sst`, `lts`, `eis`, `omega700` | MERRA, ERA |
| Boundary layer | `PBLH`, `ZLCL`, `omegaE` | MERRA, ERA |
