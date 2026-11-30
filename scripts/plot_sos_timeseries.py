import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
import xarray as xr

# ============================================================
# 1. USER SETTINGS & CONFIGURATION
# ============================================================

# Variable label for the y-axis
VARIABLE_LABEL = "Global Surface Salinity (SOS) [PSU]"

# X-axis limits (time range)
X_MIN = 1800
X_MAX = 2250
X_TICK_INTERVAL = 50

# ============================================================
# 2. DATA LOADING
# INSTRUCTIONS FOR CO-AUTHORS:
# Load your model timeseries dataset (containing the rolling mean branches) 
# for each model below. If a model data is not yet available, set its variable to None.
# ============================================================

# --- 1. ACCESS-ESM1.5 ---
# access_ds = xr.open_dataset('/path/to/ACCESS_sos_rolling10y.nc')
access_ds = None

# --- 2. CESM2 ---
# cesm2_ds = xr.open_dataset('/path/to/CESM2_sos_rolling10y.nc')
cesm2_ds = None

# --- 3. EC-Earth-ESM-1 ---
# ecearth_ds = xr.open_dataset('/path/to/ECEarth_sos_rolling10y.nc')
ecearth_ds = None

# --- 4. GFDL-ESM2M ---
# gfdl_ds = xr.open_dataset('/path/to/GFDL_sos_rolling10y.nc')
gfdl_ds = None

# --- 5. GISS ---
# giss_ds = xr.open_dataset('/path/to/GISS_sos_rolling10y.nc')
giss_ds = None

# --- 6. IPSL-CM6-ESMCO2 (Already processed and saved) ---
ipsl_nc_path = 'sos_global_all_experiments_rolling10y.nc'
try:
    ipsl_ds = xr.open_dataset(ipsl_nc_path)
except FileNotFoundError:
    ipsl_ds = None
    print(f"Warning: IPSL dataset '{ipsl_nc_path}' not found. Subplot will show placeholder.")

# --- 7. MIROC-ES2L ---
# miroc_ds = xr.open_dataset('/path/to/MIROC_sos_rolling10y.nc')
miroc_ds = None

# --- 8. MPI ---
# mpi_ds = xr.open_dataset('/path/to/MPI_sos_rolling10y.nc')
mpi_ds = None

# --- 9. UKESM ---
# ukesm_ds = xr.open_dataset('/path/to/UKESM_sos_rolling10y.nc')
ukesm_ds = None


# Dictionary mapping model names to their respective datasets
MODELS_DATA = {
    "ACCESS-ESM1.5": access_ds,
    "CESM2": cesm2_ds,
    "EC-Earth-ESM-1": ecearth_ds,
    "GFDL-ESM2M": gfdl_ds,
    "GISS": giss_ds,
    "IPSL-CM6-ESMCO2": ipsl_ds,
    "MIROC-ES2L": miroc_ds,
    "MPI": mpi_ds,
    "UKESM": ukesm_ds,
}


# ============================================================
# 3. COLOR PALETTES CONFIGURATION
# ============================================================

red_shades = ["#67000D", "#CB181D", "#FB6A4A"]
blue_shades = ["#08306B", "#2171B5", "#6BAED6", "#74A9CF"]


# ============================================================
# 4. FIGURE AND SUBPLOTS SETUP (3x3 Grid - Larger Size)
# ============================================================

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
    "pdf.fonttype": 42,
    "ps.fonttype": 42
})

# Tamanho grande da figura
fig, axes = plt.subplots(3, 3, figsize=(22, 16.5), dpi=150, sharex=True, sharey=True)
axes = axes.flatten()

# Ajuste de layout (bottom adequado para o Year e a legenda abaixo)
fig.subplots_adjust(
    left=0.06,
    right=0.97,
    top=0.93,
    bottom=0.17,
    wspace=0.15,
    hspace=0.28
)

model_names = list(MODELS_DATA.keys())
handles_sample, labels_sample = None, None

for i, model_name in enumerate(model_names):
    ax = axes[i]
    ax.set_facecolor("#FAFAFA")
    
    ds = MODELS_DATA[model_name]
    
    if ds is not None:
        # --- Plot ESM Branch ---
        if "sos_esm_up" in ds:
            h1, = ax.plot(ds.year, ds["sos_esm_up"], color=red_shades[0], linewidth=1.5, label="esm-up2p0")
        if "sos_esm_stab" in ds:
            h2, = ax.plot(ds.year, ds["sos_esm_stab"], color=red_shades[1], linewidth=1.5, label="esm-up2p0-gwl2p0")
        if "sos_esm_down" in ds:
            h3, = ax.plot(ds.year, ds["sos_esm_down"], color=red_shades[2], linewidth=1.5, label="esm-up2p0-gwl2p0-50y-dn2p0")

        # --- Plot TIPMIP-Ocean Branch ---
        if "sos_tip_aa" in ds:
            h4, = ax.plot(ds.year, ds["sos_tip_aa"], color=blue_shades[0], linewidth=1.5, label="tipmip-ocn-p1t1-Aa")
        if "sos_tip_ab" in ds:
            h5, = ax.plot(ds.year, ds["sos_tip_ab"], color=blue_shades[1], linewidth=1.5, label="tipmip-ocn-p1t1-Ab")
        if "sos_tip_ac" in ds:
            h6, = ax.plot(ds.year, ds["sos_tip_ac"], color=blue_shades[2], linewidth=1.5, label="tipmip-ocn-p1t1-Ac")
        if "sos_tip_ad" in ds and ds["sos_tip_ad"].size > 0:
            h7, = ax.plot(ds.year, ds["sos_tip_ad"], color=blue_shades[3], linewidth=1.5, label="tipmip-ocn-p1t1-Ad")

        # --- Plot piControl Reference ---
        if "sos_picontrol" in ds:
            h8, = ax.plot(ds.year, ds["sos_picontrol"], color="black", linewidth=1.2, linestyle="--", label="piControl", zorder=1)
        
        # Captura os handles e labels do primeiro modelo válido para usar na legenda global
        if handles_sample is None:
            handles_sample, labels_sample = ax.get_legend_handles_labels()
    else:
        # Placeholder text if data is missing/not loaded yet
        ax.text(
            0.5, 0.5, "Data not loaded\nor pending",
            transform=ax.transAxes,
            ha="center", va="center",
            fontsize=10, color="#666666", style="italic",
            bbox=dict(boxstyle="round,pad=0.4", fc="#EAEAEA", ec="#CCCCCC", alpha=0.8)
        )

    # Set subplot title with model name
    ax.set_title(model_name, fontsize=11, fontweight="bold", pad=6, color="#222222")

    # Axis configuration
    ax.set_xlim(X_MIN, X_MAX)
    ax.set_xticks(range(X_MIN, X_MAX + 1, X_TICK_INTERVAL))

    ax.tick_params(axis="both", which="major", labelsize=9, width=1.0, length=4)
    ax.tick_params(axis="both", which="minor", width=0.6, length=2)
    ax.minorticks_on()

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_linewidth(1.0)
    ax.spines["bottom"].set_linewidth(1.0)
    ax.spines["left"].set_color("#333333")
    ax.spines["bottom"].set_color("#333333")

    ax.grid(axis="y", which="major", linewidth=0.5, alpha=0.25)
    ax.set_axisbelow(True)


# ============================================================
# 5. COMMON LABELS & LEGEND PLACEMENT
# ============================================================

# Adiciona o 'Year' diretamente no eixo X do subplot central inferior (índice 7)
axes[7].set_xlabel("Year", fontsize=12, fontweight="bold", labelpad=10, color="#111111")

# Rótulo do eixo Y comum na lateral esquerda da figura
fig.text(0.02, 0.5, VARIABLE_LABEL, ha="center", va="center", rotation="vertical", fontsize=12, fontweight="bold", color="#111111")

# Legenda global única logo abaixo do "Year"
if handles_sample is not None:
    fig.legend(
        handles_sample,
        labels_sample,
        loc="upper center",
        bbox_to_anchor=(0.50, 0.07),  # Posicionada logo abaixo do eixo X inferior
        fontsize=10,
        frameon=True,
        facecolor="white",
        edgecolor="#CCCCCC",
        framealpha=0.9,
        ncol=4                         # 4 colunas em linha horizontal
    )


# ============================================================
# 6. SAVE AND DISPLAY
# ============================================================

output_pdf = "TIPMIP_all_models_sos_timeseries.pdf"
fig.savefig(
    output_pdf,
    dpi=500,
    bbox_inches="tight",
    format="pdf"
)

print(f"Multi-model timeseries figure successfully saved to {output_pdf}")

plt.show()
plt.close(fig)
