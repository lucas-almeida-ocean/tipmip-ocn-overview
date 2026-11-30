# tipmip-ocn-overview

Multi-model ocean overview and visualization scripts for the **TIPMIP** (*Tipping Point Modelling Intercomparison Project*) framework.

## Overview

This repository provides standardized plotting scripts to compare global ocean diagnostics across TIPMIP models in a multi-panel grid layout (for example, models such as **IPSL-CM6-ESMCO2** and additional participating models as they become available).

The list of models is designed to be extensible over time. Models without loaded datasets are automatically displayed as `"Data not loaded or pending"` placeholders, making it easy for co-authors to progressively add their model outputs.

## Repository Structure

```text
tipmip-ocn-overview/
├── scripts/
│   ├── plot_sos_timeseries.py       # Multi-model 10-year rolling mean timeseries plot
│   └── plot_sos_difference_map.py   # Multi-model spatial difference map (Robinson projection)
├── outputs/
│   ├── TIPMIP_all_models_sos_timeseries_legendBottom.pdf
│   └── TIPMIP_all_models_difference_map.pdf
├── data/                            # Local NetCDF input files (ignored by Git)
├── requirements.txt                 # Python dependencies
├── .gitignore
└── README.md

