import numpy as np
import xarray as xr
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import cartopy.crs as ccrs
import cartopy.feature as cfeature

# ============================================================
# 1. USER SETTINGS & CONFIGURATION
# ============================================================

# Name of the variable to display on the colorbar label
VARIABLE_NAME = "SOS"

# Units of the variable (supports LaTeX formatting, e.g., g kg$^{-1}$, °C, m)
VARIABLE_UNITS = "g kg$^{-1}$"

# Data limits for the colormap (adjust VMIN and VMAX based on your data range)
VMIN = -3
VMAX = 3

# Colorbar ticks spacing
CBAR_TICKS = np.arange(VMIN, VMAX + 1, 1)

# Cartopy map resolution ("110m" for fast testing, "50m" or "10m" for final publication)
MAP_RESOLUTION = "50m"

# ============================================================
# 2. DATA LOADING
# INSTRUCTIONS FOR CO-AUTHORS:
# Load your model difference data (xarray DataArray) for each model below.
# Ensure that each DataArray includes navigation coordinates (.nav_lon and .nav_lat,
# or standard 2D/1D lon/lat grids). If a model data is not yet available, 
# set its variable to None.
# ============================================================

# --- 1. ACCESS-ESM1.5 ---
# access_diff = xr.open_dataarray('/path/to/ACCESS_diff.nc')
access_diff = None

# --- 2. CESM2 ---
# cesm2_diff = xr.open_dataarray('/path/to/CESM2_diff.nc')
cesm2_diff = None

# --- 3. EC-Earth-ESM-1 ---
# ecearth_diff = xr.open_dataarray('/path/to/ECEarth_diff.nc')
ecearth_diff = None

# --- 4. GFDL-ESM2M ---
# gfdl_diff = xr.open_dataarray('/path/to/GFDL_diff.nc')
gfdl_diff = None

# --- 5. GISS ---
# giss_diff = xr.open_dataarray('/path/to/GISS_diff.nc')
giss_diff = None

# --- 6. IPSL-CM6A-CO2 (Already processed and saved) ---
ipsl_nc_path = '/homedata/lrodrig/figures/IPSL_SOS_diff.nc'
ipsl_diff = xr.open_dataarray(ipsl_nc_path)

# --- 7. MIROC-ES2L ---
# miroc_diff = xr.open_dataarray('/path/to/MIROC_diff.nc')
miroc_diff = None

# --- 8. MPI ---
# mpi_diff = xr.open_dataarray('/path/to/MPI_diff.nc')
mpi_diff = None

# --- 9. UKESM ---
# ukesm_diff = xr.open_dataarray('/path/to/UKESM_diff.nc')
ukesm_diff = None


# Dictionary mapping model names to their respective data and grids
MODELS_DATA = {
    "ACCESS-ESM1.5": access_diff,
    "CESM2": cesm2_diff,
    "EC-Earth-ESM-1": ecearth_diff,
    "GFDL-ESM2M": gfdl_diff,
    "GISS": giss_diff,
    "IPSL-CM6A-ESMCO2": ipsl_diff,
    "MIROC-ES2L": miroc_diff,
    "MPI": mpi_diff,
    "UKESM": ukesm_diff,
}


# ============================================================
# 3. COLORMAP CONFIGURATION
# ============================================================

custom_colors = [
    "#08306b",  # Index 0: Dark Blue (VMIN)
    "#2171b5",  # Index 1: Medium Blue
    "#6baed6",  # Index 2: Light Blue
    "#c6dbef",  # Index 3: Very Pale Blue
    "#f7f7f7",  # Index 4: Pure White (Exact Center / Zero)
    "#fc9272",  # Index 5: Light Red
    "#ef3b2c",  # Index 6: Red
    "#fed976",  # Index 7: Warm Yellow transition
    "#ffcc00"   # Index 8: Strong, rich Yellow (VMAX)
]

cmap = mcolors.LinearSegmentedColormap.from_list(
    "custom_diverging_map",
    custom_colors,
    N=256
)

norm = mcolors.TwoSlopeNorm(
    vmin=VMIN,
    vcenter=0,
    vmax=VMAX
)


# ============================================================
# 4. FIGURE AND SUBPLOTS SETUP (3x3 Grid)
# ============================================================

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
    "pdf.fonttype": 42,
    "ps.fonttype": 42
})

# Create a figure with a 3x3 grid using Robinson projection
fig = plt.figure(figsize=(15, 11), dpi=150)
proj = ccrs.Robinson(central_longitude=0)

# Adjust layout spacing to leave room for the bottom colorbar
fig.subplots_adjust(
    left=0.03,
    right=0.97,
    top=0.93,
    bottom=0.10,
    wspace=0.05,
    hspace=0.15
)

# Loop through the models in alphabetical order and plot each subplot
model_names = list(MODELS_DATA.keys())
im = None  # Reference for the colorbar

for i, model_name in enumerate(model_names, start=1):
    ax = fig.add_subplot(3, 3, i, projection=proj)
    ax.set_facecolor("#F5F5F5")
    
    # Add continents background and coastlines framework
    ax.add_feature(
        cfeature.LAND.with_scale(MAP_RESOLUTION),
        facecolor="#D9D9D9",
        edgecolor="none",
        zorder=2
    )
    ax.coastlines(
        resolution=MAP_RESOLUTION,
        linewidth=0.25,
        color="#333333",
        zorder=3
    )
    ax.spines['geo'].set_linewidth(0.4)
    ax.spines['geo'].set_color('#333333')

    # Gridlines configuration
    gl = ax.gridlines(
        crs=ccrs.PlateCarree(),
        draw_labels=False,
        linewidth=0.2,
        color="gray",
        alpha=0.3,
        linestyle="--"
    )
    gl.xlocator = plt.MultipleLocator(90)
    gl.ylocator = plt.MultipleLocator(45)

    # Check if data exists for this model
    data = MODELS_DATA[model_name]
    
    if data is not None:
        # If data is available, plot it
        lon = data.nav_lon if hasattr(data, 'nav_lon') else data.lon
        lat = data.nav_lat if hasattr(data, 'nav_lat') else data.lat
        
        im = ax.pcolormesh(
            lon,
            lat,
            data,
            cmap=cmap,
            norm=norm,
            shading="auto",
            transform=ccrs.PlateCarree(),
            rasterized=True,
            zorder=1
        )
    else:
        # If data is missing/not loaded yet, add an informative text placeholder inside the subplot
        ax.text(
            0.5, 0.5, "Data not loaded\nor pending",
            transform=ax.transAxes,
            ha="center", va="center",
            fontsize=8, color="#666666", style="italic",
            bbox=dict(boxstyle="round,pad=0.3", fc="#EAEAEA", ec="#CCCCCC", alpha=0.8)
        )

    # Set subplot title with the model name
    ax.set_title(model_name, fontsize=10, fontweight="bold", pad=5, color="#222222")


# ============================================================
# 5. SINGLE SHARED COLORBAR (Bottom)
# ============================================================

# Create an axes position for the shared colorbar at the bottom
cbar_ax = fig.add_axes([0.30, 0.05, 0.40, 0.025]) # [left, bottom, width, height]

if im is not None:
    cbar = fig.colorbar(
        im,
        cax=cbar_ax,
        orientation="horizontal",
        ticks=CBAR_TICKS,
        extend="both"
    )
    
    cbar.set_label(
        f"{VARIABLE_NAME} difference ({VARIABLE_UNITS})",
        fontsize=9,
        labelpad=5,
        color="#111111"
    )
    
    cbar.ax.tick_params(
        labelsize=8,
        length=2.5,
        width=0.5,
        colors="#111111"
    )
    cbar.outline.set_linewidth(0.5)
    cbar.outline.set_edgecolor("#333333")


# ============================================================
# 6. SAVE AND DISPLAY
# ============================================================

output_pdf = "TIPMIP_all_models_difference_map.pdf"
fig.savefig(
    output_pdf,
    dpi=500,
    bbox_inches="tight",
    format="pdf"
)

print(f"Multi-model figure successfully saved to {output_pdf}")

plt.show()
plt.close(fig)
