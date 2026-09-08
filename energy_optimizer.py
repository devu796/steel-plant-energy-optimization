import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


# =======================================================================
# STEEL PLANT ENERGY BALANCE & SEC OPTIMIZATION
# =======================================================================
# Purpose:
# Estimate plant-level specific energy consumption (SEC) for a synthetic
# integrated steel plant and quantify energy-saving potential from:
#
#   1. Excess-air reduction in the Reheating Furnace (RHF)
#   2. Combustion-air preheating using a flue-gas recuperator
#
# The model uses synthetic operating data and simplified first-principles
# energy balances. It is intended for engineering analysis, not plant
# control or design.
# =======================================================================


# =======================================================================
# 1. MODEL CONFIGURATION
# =======================================================================

np.random.seed(42)

# Simulation period
DAYS = 90
HOURS = DAYS * 24

# -----------------------------------------------------------------------
# Fuel properties
# -----------------------------------------------------------------------
# Lower Heating Values (LHV) of representative steel-plant byproduct gases
LHV_BFG = 3.3       # MJ/Nm^3, Blast Furnace Gas
LHV_COG = 17.5      # MJ/Nm^3, Coke Oven Gas

# -----------------------------------------------------------------------
# Reheating Furnace combustion assumptions
# -----------------------------------------------------------------------
T_AMBIENT = 30.0    # deg C
T_FLUE_IN = 650.0   # deg C, assumed flue-gas temperature entering recuperator

CP_FLUE = 0.0014    # MJ/(Nm^3 K), simplified mean flue-gas heat capacity
CP_AIR = 0.0013     # MJ/(Nm^3 K), simplified mean combustion-air heat capacity

# Approximate stoichiometric air demand:
# BFG: 0.7 Nm^3 air / Nm^3 fuel
# COG: 4.5 Nm^3 air / Nm^3 fuel
STOICH_AIR_BFG = 0.7
STOICH_AIR_COG = 4.5

# Excess-air operating conditions
EXCESS_AIR_BASELINE = 0.25       # 25%
EXCESS_AIR_OPTIMIZED = 0.10      # 10%

# Recuperator target
T_AIR_TARGET = 280.0             # deg C

# Recuperator effectiveness
# Used to limit the maximum recoverable heat from the hot and cold streams.
RECUPERATOR_EFFECTIVENESS = 0.45


# =======================================================================
# 2. SYNTHETIC PLANT OPERATIONAL DATA
# =======================================================================
# Hourly crude-steel production is generated synthetically to represent
# changing operating throughput over a 90-day campaign.

production_tph = np.random.normal(
    loc=300,
    scale=25,
    size=HOURS
)

production_tph = np.clip(
    production_tph,
    200,
    360
)


# =======================================================================
# 3. UNIT-WISE FUEL GAS CONSUMPTION
# =======================================================================
# The synthetic plant contains two representative fuel-consuming units:
#
#   A. Blast Furnace hot-blast stoves
#   B. Reheating Furnace
#
# Fuel consumption is correlated with production throughput and includes
# random operating variation.


# -----------------------------------------------------------------------
# A. Blast Furnace hot-blast stoves
# -----------------------------------------------------------------------

bf_bfg_flow = (
    production_tph * 500
    + np.random.normal(0, 5000, size=HOURS)
)

bf_cog_flow = (
    production_tph * 25
    + np.random.normal(0, 500, size=HOURS)
)


# -----------------------------------------------------------------------
# B. Reheating Furnace
# -----------------------------------------------------------------------

rhf_bfg_flow = (
    production_tph * 350
    + np.random.normal(0, 4000, size=HOURS)
)

rhf_cog_flow = (
    production_tph * 60
    + np.random.normal(0, 1000, size=HOURS)
)


# Prevent physically meaningless negative flow values caused by
# random variation.

bf_bfg_flow = np.clip(bf_bfg_flow, 0, None)
bf_cog_flow = np.clip(bf_cog_flow, 0, None)

rhf_bfg_flow = np.clip(rhf_bfg_flow, 0, None)
rhf_cog_flow = np.clip(rhf_cog_flow, 0, None)


# =======================================================================
# 4. BASELINE PLANT ENERGY BALANCE
# =======================================================================

# Total plant-wide fuel-gas flow
total_bfg_flow = bf_bfg_flow + rhf_bfg_flow
total_cog_flow = bf_cog_flow + rhf_cog_flow


# Fuel-energy input for each unit
bf_energy_GJ = (
    bf_bfg_flow * LHV_BFG
    + bf_cog_flow * LHV_COG
) / 1000.0

rhf_energy_GJ = (
    rhf_bfg_flow * LHV_BFG
    + rhf_cog_flow * LHV_COG
) / 1000.0


# Total plant-wide baseline energy input
baseline_energy_GJ = bf_energy_GJ + rhf_energy_GJ


# Baseline Specific Energy Consumption
# Units: GJ per tonne of crude steel
baseline_sec = baseline_energy_GJ / production_tph


# =======================================================================
# 5. REHEATING FURNACE STOICHIOMETRIC AIR REQUIREMENT
# =======================================================================
# Simplified first-principles estimate:
#
# Stoichiometric air =
#       BFG flow × BFG air requirement
#     + COG flow × COG air requirement

rhf_stoich_air = (
    rhf_bfg_flow * STOICH_AIR_BFG
    + rhf_cog_flow * STOICH_AIR_COG
)


# =======================================================================
# 6. INTERVENTION 1 — EXCESS-AIR REDUCTION
# =======================================================================
# Baseline:
#   25% excess air
#
# Improved:
#   10% excess air
#
# The reduction in combustion-air flow reduces the sensible heat carried
# out with the flue gas, subject to the assumption that the furnace can
# operate safely and completely at the selected excess-air level.


air_baseline = (
    rhf_stoich_air * (1 + EXCESS_AIR_BASELINE)
)

air_optimized = (
    rhf_stoich_air * (1 + EXCESS_AIR_OPTIMIZED)
)


# -----------------------------------------------------------------------
# Simplified flue-gas volumetric flow
# -----------------------------------------------------------------------
# For this conceptual model:
#
# flue-gas flow ≈ fuel-gas flow + combustion-air flow
#
# This is a simplified volumetric approximation rather than a detailed
# combustion-product composition calculation.

rhf_fuel_gas_flow = rhf_bfg_flow + rhf_cog_flow

flue_baseline_flow = (
    rhf_fuel_gas_flow + air_baseline
)

flue_optimized_flow = (
    rhf_fuel_gas_flow + air_optimized
)


# -----------------------------------------------------------------------
# Flue-gas sensible heat loss
# -----------------------------------------------------------------------
# Q = V_dot × Cp × Delta T

Q_flue_baseline_MJ = (
    flue_baseline_flow
    * CP_FLUE
    * (T_FLUE_IN - T_AMBIENT)
)

Q_flue_optimized_MJ = (
    flue_optimized_flow
    * CP_FLUE
    * (T_FLUE_IN - T_AMBIENT)
)


# Energy saving from reducing excess air
delta_Q_air_trim_MJ = (
    Q_flue_baseline_MJ
    - Q_flue_optimized_MJ
)


# =======================================================================
# 7. INTERVENTION 2 — COMBUSTION-AIR PREHEATING
# =======================================================================
# A recuperator transfers heat from hot flue gas to combustion air.
#
# The calculation uses a simplified effectiveness approach:
#
#   Q_actual = effectiveness × Q_max
#
# but also limits recovered heat to the amount required to reach the
# selected target combustion-air temperature.
#
# Therefore:
#
#   Q_actual = min(Q_effectiveness_limit, Q_target_temperature)
#
# This prevents the model from recovering more heat than the hot stream
# and recuperator can physically provide.


# Heat-capacity rates
C_hot_MJ_per_hr_K = (
    flue_optimized_flow * CP_FLUE
)

C_cold_MJ_per_hr_K = (
    air_optimized * CP_AIR
)


# Minimum and maximum heat-capacity rates
C_min = np.minimum(
    C_hot_MJ_per_hr_K,
    C_cold_MJ_per_hr_K
)

C_max = np.maximum(
    C_hot_MJ_per_hr_K,
    C_cold_MJ_per_hr_K
)


# Maximum theoretical heat transfer
Q_max_MJ = (
    C_min
    * (T_FLUE_IN - T_AMBIENT)
)


# Effectiveness-limited heat transfer
Q_effectiveness_limit_MJ = (
    RECUPERATOR_EFFECTIVENESS
    * Q_max_MJ
)


# Heat required to raise combustion air from 30 deg C to target
Q_target_air_MJ = (
    C_cold_MJ_per_hr_K
    * (T_AIR_TARGET - T_AMBIENT)
)


# Actual recoverable heat
Q_recuperated_MJ = np.minimum(
    Q_effectiveness_limit_MJ,
    Q_target_air_MJ
)


# -----------------------------------------------------------------------
# Actual outlet temperatures
# -----------------------------------------------------------------------

T_air_out = (
    T_AMBIENT
    + Q_recuperated_MJ / C_cold_MJ_per_hr_K
)

T_flue_out = (
    T_FLUE_IN
    - Q_recuperated_MJ / C_hot_MJ_per_hr_K
)


# Prevent numerical issues in case of extremely small flow rates
T_air_out = np.nan_to_num(
    T_air_out,
    nan=T_AMBIENT,
    posinf=T_AIR_TARGET,
    neginf=T_AMBIENT
)

T_flue_out = np.nan_to_num(
    T_flue_out,
    nan=T_FLUE_IN,
    posinf=T_FLUE_IN,
    neginf=T_FLUE_IN
)


# =======================================================================
# 8. TOTAL ENERGY SAVINGS
# =======================================================================
# Both interventions reduce the equivalent fuel-energy requirement:
#
#   Total savings =
#       savings from excess-air reduction
#       + useful heat recovered by recuperator
#
# The calculation assumes the required production and useful process duty
# remain unchanged.


total_savings_GJ = (
    delta_Q_air_trim_MJ
    + Q_recuperated_MJ
) / 1000.0


# Optimized plant energy requirement
optimized_energy_GJ = (
    baseline_energy_GJ
    - total_savings_GJ
)


# Optimized SEC
optimized_sec = (
    optimized_energy_GJ
    / production_tph
)


# =======================================================================
# 9. PERFORMANCE METRICS
# =======================================================================

mean_baseline_sec = np.mean(baseline_sec)

mean_optimized_sec = np.mean(optimized_sec)

actual_pct_reduction = (
    (mean_baseline_sec - mean_optimized_sec)
    / mean_baseline_sec
) * 100.0


mean_air_trim_savings_GJ_hr = (
    np.mean(delta_Q_air_trim_MJ) / 1000.0
)

mean_recuperator_heat_GJ_hr = (
    np.mean(Q_recuperated_MJ) / 1000.0
)

mean_total_savings_GJ_hr = (
    np.mean(total_savings_GJ)
)

mean_air_out_temperature = np.mean(T_air_out)

mean_flue_out_temperature = np.mean(T_flue_out)


# =======================================================================
# 10. RESULTS TABLE
# =======================================================================

results = pd.DataFrame({
    "Metric": [
        "Mean baseline SEC",
        "Mean optimized SEC",
        "SEC reduction",
        "Mean excess-air trim saving",
        "Mean recuperator heat recovery",
        "Mean total energy saving",
        "Mean combustion-air outlet temperature",
        "Mean flue-gas outlet temperature"
    ],
    "Value": [
        mean_baseline_sec,
        mean_optimized_sec,
        actual_pct_reduction,
        mean_air_trim_savings_GJ_hr,
        mean_recuperator_heat_GJ_hr,
        mean_total_savings_GJ_hr,
        mean_air_out_temperature,
        mean_flue_out_temperature
    ],
    "Units": [
        "GJ/tcs",
        "GJ/tcs",
        "%",
        "GJ/hr",
        "GJ/hr",
        "GJ/hr",
        "deg C",
        "deg C"
    ]
})


# =======================================================================
# 11. PRINT RESULTS
# =======================================================================

print("=" * 72)
print("STEEL PLANT ENERGY BALANCE & SEC OPTIMIZATION")
print("=" * 72)

print(f"Simulation period:                 {DAYS} days")
print(f"Hourly observations:               {HOURS}")

print("-" * 72)

print(f"Mean baseline SEC:                 {mean_baseline_sec:.3f} GJ/tcs")
print(f"Mean optimized SEC:                {mean_optimized_sec:.3f} GJ/tcs")
print(f"Calculated SEC reduction:           {actual_pct_reduction:.2f}%")

print("-" * 72)

print(
    f"Mean excess-air trim saving:       "
    f"{mean_air_trim_savings_GJ_hr:.3f} GJ/hr"
)

print(
    f"Mean recuperator heat recovery:    "
    f"{mean_recuperator_heat_GJ_hr:.3f} GJ/hr"
)

print(
    f"Mean total energy saving:          "
    f"{mean_total_savings_GJ_hr:.3f} GJ/hr"
)

print("-" * 72)

print(
    f"Mean combustion-air outlet temp:   "
    f"{mean_air_out_temperature:.1f} deg C"
)

print(
    f"Mean flue-gas outlet temp:         "
    f"{mean_flue_out_temperature:.1f} deg C"
)

print("=" * 72)


# =======================================================================
# 12. 90-DAY DATAFRAME
# =======================================================================

df = pd.DataFrame({
    "Production_tph": production_tph,

    "BF_BFG_Nm3_hr": bf_bfg_flow,
    "BF_COG_Nm3_hr": bf_cog_flow,

    "RHF_BFG_Nm3_hr": rhf_bfg_flow,
    "RHF_COG_Nm3_hr": rhf_cog_flow,

    "Baseline_Energy_GJ_hr": baseline_energy_GJ,
    "Baseline_SEC_GJ_tcs": baseline_sec,

    "Stoich_Air_Nm3_hr": rhf_stoich_air,

    "Baseline_Air_Nm3_hr": air_baseline,
    "Optimized_Air_Nm3_hr": air_optimized,

    "Flue_Baseline_Nm3_hr": flue_baseline_flow,
    "Flue_Optimized_Nm3_hr": flue_optimized_flow,

    "Air_Trim_Saving_GJ_hr": delta_Q_air_trim_MJ / 1000.0,

    "Recuperator_Heat_GJ_hr": Q_recuperated_MJ / 1000.0,

    "Air_Outlet_T_C": T_air_out,
    "Flue_Outlet_T_C": T_flue_out,

    "Total_Savings_GJ_hr": total_savings_GJ,

    "Optimized_Energy_GJ_hr": optimized_energy_GJ,
    "Optimized_SEC_GJ_tcs": optimized_sec
})


# =======================================================================
# 13. 24-HOUR ROLLING SEC
# =======================================================================

df["Baseline_Rolling24h"] = (
    df["Baseline_SEC_GJ_tcs"]
    .rolling(window=24)
    .mean()
)

df["Optimized_Rolling24h"] = (
    df["Optimized_SEC_GJ_tcs"]
    .rolling(window=24)
    .mean()
)


# =======================================================================
# 14. VISUALIZATION
# =======================================================================

fig, axes = plt.subplots(
    1,
    2,
    figsize=(13, 5)
)


# -----------------------------------------------------------------------
# Plot 1 — 7-Day SEC Trend
# -----------------------------------------------------------------------

subset_hours = 7 * 24

axes[0].plot(
    df["Baseline_SEC_GJ_tcs"].iloc[:subset_hours],
    alpha=0.35,
    label="Baseline Hourly SEC"
)

axes[0].plot(
    df["Baseline_Rolling24h"].iloc[:subset_hours],
    linewidth=2,
    label="Baseline 24h Rolling Mean"
)

axes[0].plot(
    df["Optimized_Rolling24h"].iloc[:subset_hours],
    linewidth=2,
    label="Optimized 24h Rolling Mean"
)

axes[0].set_title(
    "7-Day Plant SEC & 24-Hour Rolling Trend"
)

axes[0].set_xlabel(
    "Operating Hours"
)

axes[0].set_ylabel(
    "SEC (GJ/t crude steel)"
)

axes[0].legend(
    fontsize=8
)

axes[0].grid(
    True,
    linestyle=":",
    alpha=0.6
)


# -----------------------------------------------------------------------
# Plot 2 — 90-Day SEC Distribution
# -----------------------------------------------------------------------

axes[1].hist(
    df["Baseline_SEC_GJ_tcs"],
    bins=30,
    alpha=0.6,
    edgecolor="black",
    label="Baseline"
)

axes[1].hist(
    df["Optimized_SEC_GJ_tcs"],
    bins=30,
    alpha=0.6,
    edgecolor="black",
    label="Optimized"
)

axes[1].axvline(
    mean_baseline_sec,
    linestyle="--",
    label=f"Baseline Mean = {mean_baseline_sec:.2f}"
)

axes[1].axvline(
    mean_optimized_sec,
    linestyle="--",
    label=f"Optimized Mean = {mean_optimized_sec:.2f}"
)

axes[1].set_title(
    "SEC Distribution — 90-Day Campaign"
)

axes[1].set_xlabel(
    "SEC (GJ/t crude steel)"
)

axes[1].set_ylabel(
    "Frequency (hours)"
)

axes[1].legend(
    fontsize=8
)

axes[1].grid(
    True,
    linestyle=":",
    alpha=0.6
)


plt.tight_layout()


# =======================================================================
# 15. SAVE OUTPUT
# =======================================================================

plt.savefig(
    "sec_optimization_results.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
