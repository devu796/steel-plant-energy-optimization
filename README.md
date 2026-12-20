# Steel Plant Energy Balance & SEC Optimization

A first-principles computational energy model developed to estimate **Specific Energy Consumption (SEC)** and evaluate thermal-efficiency improvement strategies for a simulated integrated steel plant using 90 days of synthetic operating data.

## Process Overview

- **Domain:** Thermal Energy Balances, Industrial Utilities, Combustion Stoichiometry
- **Byproduct Fuels:** Blast Furnace Gas (BFG, LHV: 3.3 MJ/Nm³) and Coke Oven Gas (COG, LHV: 17.5 MJ/Nm³)
- **Simulated Units:** Blast Furnace Hot-Blast Stoves and Reheating Furnace (RHF)
- **Key Performance Indicator:** Specific Energy Consumption (SEC, GJ/tcs — gigajoules per tonne of crude steel)

## Engineering Interventions & Thermodynamic Basis

### 1. Excess-Air Optimization (Combustion Air Control)

- Reduced the baseline excess-air ratio from 25% (λ = 1.25) to 10% (λ = 1.10).
- Evaluated the potential reduction in flue-gas sensible heat losses by limiting excess combustion air and the associated heating of nitrogen and residual oxygen.

The flue-gas sensible heat loss is estimated using:


```math
Q_{\text{flue}} = \dot{V}_{\text{flue}} \times C_{p,\text{flue}} \times (T_{\text{flue}} - T_{\text{ambient}})
```

### 2. Convective Air Recuperation


- Modelled a counter-flow air recuperator with an assumed thermal effectiveness of 0.45.
- Evaluated heat recovery from flue gas at 650°C to preheat incoming combustion air from 30°C to a target temperature of 280°C.
- Quantified the recovered thermal duty and its potential to reduce the primary fuel-gas requirement.

### Key Outcomes (90-Day Simulation Campaign)
* **Baseline Mean SEC:** 4.290 GJ/tcs *(selected byproduct fuel-gas units: BF stoves + RHF)*
* **Optimized Mean SEC:** 4.039 GJ/tcs
* **Calculated SEC Reduction:** 5.85%
* **Mean Excess-Air Trim Saving:** 20.167 GJ/hr
* **Mean Recuperator Heat Recovery:** 55.375 GJ/hr
* **Mean Total Energy Saving:** 75.543 GJ/hr
* **Mean Air / Flue-Gas Outlet Temperatures:** 280.0 °C / 515.3 °C *(capped at the 280 °C preheat target; effective ε ≈ 0.40)*



*Note: Results are model-based estimates derived from synthetic operating data and assumed intervention parameters. They represent projected energy-efficiency improvements, not experimentally validated or actual plant performance.*

## Tools & Technologies

- Python
- NumPy
- Pandas
- Matplotlib
- First-principles energy balance calculations

## Project Scope

The project demonstrates the application of combustion fundamentals, thermal energy balances, industrial fuel-gas utilisation and energy-efficiency benchmarking to a simulated integrated steel plant.
