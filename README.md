# Steel Plant Fuel Gas Energy Balance & SEC Optimization

A first-principles computational energy model estimating Specific Energy Consumption (SEC) and evaluating waste heat recovery interventions for an integrated steel plant.

## Process Overview
- **Domain:** Thermal Energy Balances, Industrial Utilities, Combustion Stoichiometry
- **Byproduct Fuels:** Blast Furnace Gas (BFG, LHV: 3.3 MJ/Nm³) and Coke Oven Gas (COG, LHV: 17.5 MJ/Nm³)
- **Simulated Units:** Blast Furnace Hot Blast Stoves & Reheating Furnace (RHF)
- **Key Performance Indicator:** Specific Energy Consumption (GJ / tonne of crude steel)

## Engineering Interventions & Physics
1. **Excess-Air Trimming (Oxygen-Trim Control):**
   - Baseline excess air at 25% ($\lambda = 1.25$) reduced to 10% ($\lambda = 1.10$).
   - Minimizes the sensible heat carried away by non-reactive nitrogen and excess oxygen:
     $$Q_{\text{flue loss}} = \dot{V}_{\text{flue}} \cdot C_{p,\text{flue}} \cdot (T_{\text{flue, in}} - T_{\text{ambient}})$$
2. **Convective Air Recuperation:**
   - Evaluated a counter-flow recuperator ($\varepsilon = 0.45$) exchanging heat between hot flue gas (650°C) and incoming combustion air (30°C).
   - Recovered thermal duty reduces the net primary fuel gas requirement.

## Key Outcomes (90-Day Simulation Campaign)
- **Baseline Mean SEC:** ~4.29 GJ/tcs
- **Optimized Mean SEC:** ~4.06 GJ/tcs
- **Mathematically Derived Reduction:** **~5.2%**
- **Average Thermal Energy Recovered:** ~54.8 GJ/hr

## Results
![SEC Optimization Results](sec_optimization_results.png)
