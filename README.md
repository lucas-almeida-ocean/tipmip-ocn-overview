# tipmip-ocn-overview

Standardized multi-model plotting scripts for the **TIPMIP-OCEAN** overview paper.

## Overview

This repository provides standardized visualization code to generate publication-ready figures for the **TIPMIP-OCEAN** overview paper, which examines multi-model climate responses to strong AMOC weakening (e.g., *exp. A*) across multiple Earth system realms (climate, ocean biogeochemistry and carbon cycle, sea ice, ice sheets, and vegetation).

The plotting scripts organize model outputs into a unified multi-panel grid layout. The list of models is designed to be extensible over time: models without loaded datasets are automatically displayed as `"Data not loaded or pending"` placeholders, allowing co-authors to progressively integrate their model results.

## Repository Structure

```text
tipmip-ocn-overview/
├── scripts/
│   ├── plot_timeseries.py       # Multi-model 10-year rolling mean timeseries plot
│   └── plot_map.py              # Multi-model spatial difference map (Robinson projection)
├── outputs/
│   ├── TIPMIP_all_models_sos_timeseries.pdf
│   └── TIPMIP_all_models_difference_map.pdf
├── .gitignore
└── README.md
