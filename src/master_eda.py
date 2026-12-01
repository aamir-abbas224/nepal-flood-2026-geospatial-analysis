# %%
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# %%
PROJECT_ROOT = Path.cwd().parent

clean_master_csv: Path = (
    PROJECT_ROOT / "data" / "CLEANED_NEPAL_FLOOD_DATA" / "CLEAN_MASTER_DATA_FILE.csv"
)

print(clean_master_csv)

# %%
df = pd.read_csv(clean_master_csv)

# %%
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\nData types:")
print(df.dtypes.value_counts())

print("\nMemory usage:")
print(df.memory_usage(deep=True).sum() / (1024**2), "MB")

# %%
missing_values = [
    "Unspecified",
    "Not Provided",
    "Not Available",
    "Not Applicable",
    "not provided",
]

df_mod = df.replace(missing_values, np.nan)

# %%
# dropping columns which are compactly empty
for col in df_mod.columns:
    if df_mod[col].isna().all():
        df_mod.drop(columns=col, inplace=True)


# dropping geometry_type & coordinates as they can be used in spatial analysis in future
df_mod.drop(columns=["coordinates", "geometry_type", "country"], inplace=True)

# %%
df_mod.describe()

# %%
d_cols = []
for col in df_mod.columns:
    if col.startswith("damage"):
        d_cols.append(col)

print(d_cols)


# %%
df_mod.groupby(["damage_date", "damage_event"]).size().reset_index(
    name="incident_count"
)

# %%
df_mod.groupby(
    ["damage_date", "damage_event", "damage_type", "damaged_building"],
    dropna=False,
).size().reset_index(name="incident_count", allow_duplicates=True)

# %%
des_cols = []
for col in df_mod.columns:
    if col.startswith("destroy"):
        des_cols.append(col)

print(des_cols)


# %%
df_mod.groupby(
    des_cols,
    dropna=False,
).size().reset_index(name="incident_count", allow_duplicates=True)

# %%
d_assessment_cols = []
for col in df_mod.columns:
    if col.startswith("destroy") or col.startswith("damage"):
        d_assessment_cols.append(col)

print(d_assessment_cols)


# %%
df_mod.groupby(d_assessment_cols, dropna=False).size().reset_index(
    name="incident_count", allow_duplicates=True
)

# %%
damage_profile = pd.DataFrame(
    {
        "Available": df_mod[d_assessment_cols].notna().sum(),
        "Missing": df_mod[d_assessment_cols].isna().sum(),
        "Missing_Percentage": (df_mod[d_assessment_cols].isna().mean() * 100),
    }
)

# %%
damage_profile

# %%
# missing percentage of data of destruction and damage caused by the floods(note: the graph does not conclude when did it occur)

plt.rc("font", family="Tahoma", size=14)
missing_pct = df_mod[d_assessment_cols].isna().mean() * 100

missing_pct.sort_values().plot(
    kind="barh",
    figsize=(12, 8),
    xlabel="Missing values (%)",
    ylabel="Attribute",
    title="Missing Data Across Damage Attributes",
)
plt.xlim(0, 100)
plt.xticks(range(0, 101, 10))
plt.grid(axis="x", alpha=0.3)
plt.show()

# %%
# available percentage of data of destruction and damage caused by the floods(note: the graph does not conclude when did it occur)

available_pct = df_mod[d_assessment_cols].notna().mean() * 100

available_pct.sort_values().plot(
    kind="barh",
    xlabel="Available Value (%)",
    ylabel="Attributes",
    figsize=(12, 8),
    title="Available Data Across Damage Assessment",
)
plt.xlim(0, 100)
plt.xticks(range(0, 101, 10))
plt.grid(axis="x", alpha=0.3)
plt.show()

# %%
df_mod.groupby(["damage_event", "destroyed_building"], dropna=False).size().reset_index(
    name="incident_count", allow_duplicates=True
)

# %%
df_mod.groupby(
    [
        "damage_event",
        "destroyed_building",
        "source",
    ],
    dropna=False,
).size().reset_index(name="incident_count", allow_duplicates=True)

# %%
df_mod.groupby(
    [
        "organisation",
        "action_taken",
        "total_contributors",
        "location",
        "due_date",
        "percent_mapped",
        "percent_validated",
        "creation_date",
        "source",
    ],
    dropna=False,
).size().reset_index(name="incident_count", allow_duplicates=True)

# %%
df_mod.groupby(
    ["location", "addr_street", "municipality", "priority", "difficulty", "population"],
    dropna=False,
).size().reset_index(name="incident_count", allow_duplicates=True)

# %%
# extracting to analyze the impact on bridges

bridge_col = []

for col in df_mod.columns:
    if col.startswith("bridge") or col.endswith("bridge"):
        bridge_col.append(col)

# %%
df_mod.groupby(bridge_col, dropna=False).size().reset_index(name="incident_count")

# %%
bridge_counts = df_mod["destroyed_bridge"].value_counts()

bridge_counts.plot(
    figsize=(10, 6),
    kind="bar",
    xlabel="Recorded Bridge Category",
    ylabel="Number of Records",
    title="Recorded Bridge Destruction Categories",
)

plt.grid(axis="y", alpha=0.3)
plt.show()

# %%
# percentage of missing data across the data set

plt.rc("font", family="Tahoma")

all_missing_pct = df_mod.isna().mean() * 100

all_missing_pct.sort_values().plot(
    kind="barh",
    figsize=(16, 28),
    title="Percentage Of Missing Data Across the Set",
    xlabel="Missing in (%)",
    ylabel="Attributes",
)
plt.grid(alpha=0.8, axis="y")


# %%
# percentage of missing data across the data set

plt.rc("font", family="Tahoma")

non_missing_pct = df_mod.notna().mean() * 100

non_missing_pct.sort_values().plot(
    kind="barh",
    figsize=(16, 28),
    title="Percentage Of Available Data Across the Set",
    xlabel="Available in (%)",
    ylabel="Attributes",
)
plt.grid(alpha=0.8, axis="y")


# %%
# number of buildings damage/destroyed graph
req_assessment = [
    "damaged_building",
    "destroyed_amenity",
    "destroyed_bridge",
    "destroyed_building",
    "destroyed_highway",
    "destroyed_waterway",
]
df_mod[req_assessment].notna().sum().sort_values().plot(
    kind="barh",
    figsize=(10, 14),
    xlabel=" Damaged Structure",
    ylabel="Attribute",
    title="Damage/Destroyed Assessment",
)
plt.grid(alpha=0.8, axis="y")


# %%
df_mod[des_cols].notna().sum().sort_values().plot(
    kind="barh",
    figsize=(12, 8),
    xlabel="Destroyed Structure",
    ylabel="Attribute",
    title="Destruction Assessment",
)
plt.grid(alpha=0.8, axis="y")

# %%
# types of building destroyed (not enough data to conclude if the flood of 2026 destroyed the structures)
# dropping 'yes' from data as we cannot explicitly say what exactly was destroyed in the current analysis

building_types = [
    "House",
    "Retail",
    "Apartments",
    "School",
    "Hotel",
    "Industrial",
    "Hut",
    "Government",
]

building_counts = (
    df_mod["destroyed_building"]
    .value_counts()
    .reindex(building_types)
    .dropna()
    .sort_values()
)

building_counts.plot(
    kind="barh",
    figsize=(10, 6),
    xlabel="Number of Records",
    ylabel="Recorded Building Category",
    title="Building Recorded in Destroyed Attribute",
)

# %%
# water way and water bodies graph
water_cols = []

for col in df_mod.columns:
    if col.startswith("water") or col.endswith("waterway"):
        water_cols.append(col)

if "destroyed_waterway" not in water_cols:
    water_cols.append("destroyed_waterway")

print(water_cols)

# %%
df_mod.groupby(water_cols, dropna=False).size().reset_index(name="occurrence")

# Only 748 of 11,302 records have at least one of those attributes and the values are sparse and some appear truncated.

# %%
df_mod.groupby([df_mod["amenity"], df_mod["status"]], dropna=False).size().reset_index(
    name="occurrence"
)

# %%
# status graph for amenity

df_mod["amenity"].value_counts(dropna=True).sort_values().plot(
    figsize=(15, 20),
    kind="barh",
    xlabel="Amenity Recorded",
    ylabel="Type of Amenity",
    title="Total Amenity Recorded",
)
plt.grid(alpha=0.8)

# %%
# includes unique project id's and respective url's
df_mod[["project_id", "project_url"]].dropna().drop_duplicates()
