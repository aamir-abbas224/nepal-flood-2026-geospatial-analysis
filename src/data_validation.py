# %%
import pandas as pd
import requests
import json
from pathlib import Path

# %%
PROJECT_ROOT = Path.cwd().parent

NEPAL_FLOOD_DATA: Path = PROJECT_ROOT / "data" / "NEPAL_FLOOD_DATA"

TRANSFORMED_FOLDER: Path = PROJECT_ROOT / "data" / "TRANSFORMED_NEPAL_FLOOD_DATA"

CLEAN_FOLDER_PATH: Path = PROJECT_ROOT / "data" / "CLEANED_NEPAL_FLOOD_DATA"

UNCLEAN_MASTER_NEPAL_PATH: Path = (
    PROJECT_ROOT
    / "data"
    / "TRANSFORMED_NEPAL_FLOOD_DATA"
    / "UNCLEAN_MASTER_NEPAL_FOLDER.csv"
)

CLEAN_MASTER_NEPAL_PATH: Path = CLEAN_FOLDER_PATH / "CLEAN_MASTER_NEPAL_FOLDER.csv"

# Below links were obtained from "https://data.humdata.org/dataset/hot_flood_npl"

links: dict = {
    "Area of Interest": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL_FLOOD/combined/hot_flood_npl_aoi.geojson",
    "Bridge Damage Assessment": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL/combined/hot_flood_npl_bridge_damage.geojson",
    "Bridges Info": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL_FLOOD/bridges/hot_flood_npl_bridges_osm.geojson",
    "Destroyed & Damaged Features": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL_FLOOD/destroyed_features/hot_flood_npl_destroyed_features_osm.geojson",
    "Education Facilities": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL_FLOOD/education_facilities/hot_flood_npl_education_facilities_osm.geojson",
    "Exposed Hydropower": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL/combined/hot_flood_npl_exposed_hydropowers.geojson",
    "Financial Services": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL_FLOOD/financial_services/hot_flood_npl_financial_services_osm.geojson",
    "Flood Extent (Observed August 2027)": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL/combined/hot_flood_npl_flood_extent.geojson",
    "Health Facilities": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL_FLOOD/health_facilities/hot_flood_npl_health_facilities_osm.geojson",
    "Helipads": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL_FLOOD/helipads/hot_flood_npl_helipads_osm.geojson",
    "Layer Meta Data": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL_FLOOD/combined/hot_flood_npl_osm_metadata.json",
    "Layer Meta Data (Overture)": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL/combined/hot_flood_npl_overture_metadata.json",
    "Mapping Task Boundaries": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL/tasking_manager/hot_flood_npl_tm_projects.geojson",
    "Open Spaces": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL_FLOOD/open_spaces/hot_flood_npl_open_spaces_osm.geojson",
    "POI's": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL_FLOOD/points_of_interest/hot_flood_npl_points_of_interest_osm.geojson",
    "Police Stations": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL_FLOOD/police_stations/hot_flood_npl_police_stations_osm.geojson",
    "Residential Areas": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL_FLOOD/residential_areas/hot_flood_npl_residential_areas_osm.geojson",
    "Settlement Names": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL_FLOOD/populated_places/hot_flood_npl_populated_places_osm.geojson",
    "Waterways": "https://production-raw-data-api.s3.amazonaws.com/ISO3/NPL_FLOOD/waterways/hot_flood_npl_waterways_osm.geojson",
}


# %%
def get_key(links: dict, pos: int) -> str:
    """A helper function to get individual links

    Args:
        links (dict): a dictionary containing name of link and web-link
        pos (int): position of the link inside dictionary or list

    Returns:
        str: return the key value which is link
    """

    if pos < 0 or pos > len(links):
        return f"Out of range: {pos}"

    key = list(links.keys())

    return links.get(key[pos], "Not found")


# %%
get_key(links, 1)

# %%
#  use to check status code by sending request to each link in the link dictionary


def get_link_status(link: str):

    res = requests.get(link)

    if res.status_code == 200:
        print("Success from site data status code!")
        return res.json()  # to parse json files

    else:
        print(f"Request failed with status code : {res.status_code}")


# %%
def get_files(filename: dict):
    """A helper function to send request to each link and get json files and saves them to 'NEPAL_FLOOD_DATA'

    Args:
        filename (dict): a dictionary containing links
    """
    NEPAL_FLOOD_DATA.mkdir(parents=True, exist_ok=True)

    for name, link in filename.items():
        # download the data
        raw_data = get_link_status(link)

        # Creates filename from dictionary keys
        filename = name.replace(" ", "_")

        # save the json files in FOLDER_NAME

        file_path = NEPAL_FLOOD_DATA / f"{filename}.json"

        with open(f"{file_path}", "w") as f:
            json.dump(raw_data, f, indent=4)

        print(f"Successfully saved : {filename}.json ")


# %%
def fetch_files(link):
    """A helper function used to fetch files by calling 'get_files'

    Args:
        link (dict): a dictionary containing links

    Returns:
        _type_: None
    """
    try:
        files = get_files(link)  # calling get file function
        return files

    except Exception as e:
        print(f"Unexpected Error occurred while saving {e}")


# %%
def get_all_file():
    """A helper function that extracts data and saves them

    Returns:
        _type_: _description_
    """
    all_files = []

    try:
        for i in range(len(links)):
            dir_filename = f"{list(links)[i].replace(' ', '_')}.json"

            doc = NEPAL_FLOOD_DATA / f"{dir_filename}"

            all_files.append(doc)

        return all_files

    except Exception as e:
        print(f"Failed to get file : {e}")


# %%
fetch_files(links)
files = get_all_file()


# %%
def data_transforming_pipeline(files):
    """The function is responsible of fetching json files and transforming them into csv files"""

    transformed_folder_path = TRANSFORMED_FOLDER
    transformed_folder_path.mkdir(parents=True, exist_ok=True)

    for doc in files:
        rows = []

        # load json data
        with open(doc, "r", encoding="utf-8") as f:
            data = json.load(f)

        # skip files without geographical data
        if not isinstance(data.get("features"), list):
            print(f"Skipped file : {doc}")
            continue

        # extract properties and geometry from each feature
        for feature in data["features"]:
            geometry = feature.get("geometry") or {}

            row = {
                **(feature.get("properties") or {}),
                "geometry_type": geometry.get("type"),
                "coordinates": geometry.get("coordinates"),
            }
            rows.append(row)

        # convert extracted records to dataframe
        df = pd.DataFrame(rows)

        # convert a CSV filename based on json filename
        base_name = Path(doc).stem
        clean_file_name = f"transformed_{base_name}.csv"

        # constructing the complete output path
        full_clean_path = transformed_folder_path / clean_file_name

        # saving dataframe as CSV
        df.to_csv(full_clean_path, index=False, encoding="utf-8")

        print(f"Saved: {clean_file_name} | Rows: {len(df)}")


# %%
all_clean_files = data_transforming_pipeline(files)

# %%
# accessing uncleaned csv files from folder
dataset_name = list(links.keys())[1].replace(" ", "_")

transformed_folder_path = TRANSFORMED_FOLDER / f"transformed_{dataset_name}.csv"

# %%
# to saving data in the cleaned folder after accessing the above code

cleaned_dataset_name = list(links.keys())[1].replace(" ", "_")

cleaned_folder_path = CLEAN_FOLDER_PATH / f"cleaned_{cleaned_dataset_name}.csv"

df = pd.read_csv(transformed_folder_path)

df.to_csv(cleaned_folder_path, index=False, encoding="utf-8")


# %%
# master file for unclean data
# type: ignore # the below code combines all transformed files and saved them

all_csv_paths = [
    path
    for path in TRANSFORMED_FOLDER.glob("*.csv")
    if path.name != UNCLEAN_MASTER_NEPAL_PATH.name
]

df_list = [pd.read_csv(files) for files in all_csv_paths]

master_df = pd.concat(df_list, ignore_index=True, sort=True)

master_df.to_csv(UNCLEAN_MASTER_NEPAL_PATH, index=False, encoding="utf-8")
# %%
df = pd.read_csv(UNCLEAN_MASTER_NEPAL_PATH)

# %%
# 1. Get the raw memory usage Series
mem_series = df.memory_usage(deep=True)

# 2. Check its type to ensure it's a Pandas Series
print(type(mem_series))

# 3. Sum it manually if the attribute is missing for some reason
total_bytes = sum(mem_series)
total_mb = total_bytes / (1024**2)
print(f"{total_mb:.2f} MB")

# %%
df.info()

# %%
# below pattern was recognized when cleaning of individual files was done and 'name_en' , 'name_latin' as well as 'name_ne' has been dropped

df["name"] = df["name"].fillna(df["name_en"])
df["name"] = df["name"].fillna(df["name_latin"])
df["name"] = df["name"].fillna(df["name_ne"])

df.drop(columns=["name_latin", "name_ne", "name_en"], inplace=True)


# %%
# filling them with 'Not Applicable' as during concatenation such columns ended with missing values

df["adm0_pcode"] = df["adm0_pcode"].fillna("Not Applicable")
df["adm0_name"] = df["adm0_name"].fillna("Not Applicable")
df["adm1_pcode"] = df["adm1_pcode"].fillna("Not Applicable")
df["adm1_name"] = df["adm1_name"].fillna("Not Applicable")

df["adm2_pcode"] = df["adm2_pcode"].fillna("Not Applicable")
df["adm2_name"] = df["adm2_name"].fillna("Not Applicable")
df["adm3_pcode"] = df["adm3_pcode"].fillna("Not Applicable")
df["adm3_name"] = df["adm3_name"].fillna("Not Applicable")


# during individual cleaning , all the below columns were missing and had no meaningful impact not any interpretation could be made of them
df.drop(columns=["adm4_pcode", "adm4_name"], inplace=True)


# %%
# the below code is to check the origin of a specific column in the master data
# the purpose of finding the source is to determine and make better judgement of handling a specific column

header_list = [col for col in df.columns]

target_num = 88

target = header_list[target_num]  # index of the list to be changed for specific target

all_csvs = TRANSFORMED_FOLDER.glob("*.csv")

for path in all_csvs:
    if "MASTER" in path.stem.upper():
        continue

    columns = pd.read_csv(path, nrows=0).columns

    if target in columns:
        print(
            f"{target} was found in file {path.stem.replace('_', ' ').replace('.csv', ' ').title()}"
        )
        break
else:
    print("No such column was found in any transformed files")

# %%
df

# %%


# %%
# Width
df["width"] = df["width"].fillna("Not Provided")
df["width"] = df["width"].str.replace(" m", "", regex=False)

# Waterway
df["waterway"] = df["waterway"].fillna("not provided")
df["waterway"] = df["waterway"].str.title()
df["waterway"] = df["waterway"].str.replace("_", " ")

# Water
df["water"] = df["water"].fillna("not provided")
df["water"] = df["water"].str.title()

df["was_building_levels"] = df["was_building_levels"].fillna("not provided")

# Tunnel
df["tunnel"] = df["tunnel"].fillna("not provided")
df["tunnel"] = df["tunnel"].str.title()

# Tourism
df["tourism"] = df["tourism"].fillna("not provided")
df["tourism"] = df["tourism"].str.title()
df["tourism"] = df["tourism"].str.replace("_", " ")

df["total_contributors"] = df["total_contributors"].fillna("Not Provided")

df.drop(columns="surface", inplace=True)

# Status
df["status_original"] = df["status_original"].fillna("not provided")
df["status_original"] = df["status_original"].str.title()

df["project_url"] = df["project_url"].fillna("Not Provided")

df["status"] = df["status"].fillna("Not Provided")
df["status"] = df["status"].str.title()

df["source"] = df["source"].fillna("Not Provided")

# Shop
df["shop"] = df["shop"].fillna("Not Provided")
df["shop"] = df["shop"].str.title()

df["rooms"] = df["rooms"].fillna("Not Provided")

# River
df["river"] = df["river"].fillna("Not Provided")
df["river"] = df["river"].str.title()

df.drop(columns="railway", inplace=True)

df["province"] = df["province"].fillna("Not Provided")
df["priority"] = df["priority"].fillna("Not Provided")
df["population"] = df["population"].fillna("Not Provided")

# Place
df["place"] = df["place"].fillna("Not Provided")
df["place"] = df["place"].str.title()

df["phone"] = df["phone"].fillna("Not Provided")
df["percent_validated"] = df["percent_validated"].fillna("Not Provided")
df["percent_mapped"] = df["percent_mapped"].fillna("Not Provided")

# Organisation
df["organisation"] = df["organisation"].str.upper()
df["organisation"] = df["organisation"].fillna("not provided")
df["organisation"] = df["organisation"].str.replace("NOT PROVIDED", "Not Provided")

# Operator type
df["operator_type"] = df["operator_type"].fillna("not provided")
df["operator_type"] = df["operator_type"].str.title()

# Name
df["name"] = df["name"].fillna(df["name_en"])
df["name"] = df["name"].fillna(df["name_latin"])
df["name"] = df["name"].fillna(df["name_ne"])
df["name"] = df["name"].fillna("Not Provided")

df.drop(columns=["name_latin", "name_ne", "name_en"], inplace=True)

# Remove unwanted index columns
df.drop(columns=["Unnamed: 0.1", "Unnamed: 0"], inplace=True)

df["access"] = df["access"].fillna("Unspecified")
df["active_mappers"] = df["active_mappers"].fillna("Not Provided")

# Address
df["addr_city"] = df["addr_city"].fillna("not provided")
df["addr_city"] = df["addr_city"].str.title()

df["addr_full"] = df["addr_full"].fillna("Not Provided")
df["addr_housenumber"] = df["addr_housenumber"].fillna("Not Provided")

df["addr_street"] = df["addr_street"].str.title()
df["addr_street"] = df["addr_street"].fillna("Not available")

# Administrative information
df["adm0_pcode"] = df["adm0_pcode"].fillna("Not Applicable")
df["adm0_name"] = df["adm0_name"].fillna("Not Applicable")

df["adm1_pcode"] = df["adm1_pcode"].fillna("Not Applicable")
df["adm1_name"] = df["adm1_name"].fillna("Not Applicable")

df["adm2_pcode"] = df["adm2_pcode"].fillna("Not Applicable")
df["adm2_name"] = df["adm2_name"].fillna("Not Applicable")

df["adm3_pcode"] = df["adm3_pcode"].fillna("Not Applicable")
df["adm3_name"] = df["adm3_name"].fillna("Not Applicable")

# adm4 columns were missing during individual cleaning and had no meaningful
# impact on interpretation
df.drop(columns=["adm4_pcode", "adm4_name"], inplace=True)

# Aeroway
df["aeroway"] = df["aeroway"].fillna("Not Provided")
df["aeroway"] = df["aeroway"].str.title()

# Amenity
df["amenity"] = df["amenity"].fillna("Not Provided")
df["amenity"] = df["amenity"].str.replace("_", " ")
df["amenity"] = df["amenity"].str.title()

df["area_sq_km"] = df["area_sq_km"].fillna("Not Provided")
df["beds"] = df["beds"].fillna("Not Provided")
df["blockage"] = df["blockage"].fillna("Not Provided")

df["bridge"] = df["bridge"].fillna("Not Applicable")

# Bridge structure
df["bridge_structure"] = df["bridge_structure"].fillna("Not Provided")
df["bridge_structure"] = df["bridge_structure"].str.replace("-", " ")
df["bridge_structure"] = df["bridge_structure"].str.title()

df["buffer_meters"] = df["buffer_meters"].fillna("Not Applicable")

# Building
df["building"] = df["building"].fillna("Not Provided")
df["building"] = df["building"].str.title()

# Campaign
df["campaign"] = df["campaign"].str.replace(
    "2026 Nepal Floods", "Nepal Flood 2026", regex=False
)
df["campaign"] = df["campaign"].fillna("Nepal Flood 2026")

df["capacity_mw"] = df["capacity_mw"].fillna("Not Applicable")
df["capacity_persons"] = df["capacity_persons"].fillna("Not Provided")

# Extract information from changeset_comment
df["project_id"] = df["changeset_comment"].str.extract(r"(\d+)")
df["event"] = df["changeset_comment"].str.extract(r"#(nepal-flood-[\w+]+)")
df["action_taken"] = df["changeset_comment"].str.extract(r"(Added/updated .+)")

df.drop(columns="changeset_comment", inplace=True)

df["action_taken"] = df["action_taken"].str.title()
df["event"] = df["event"].str.replace("-", " ")
df["event"] = df["event"].str.title()

df["project_id"] = df["project_id"].fillna("Not Provided")
df["action_taken"] = df["action_taken"].fillna("Not Provided")
df["event"] = df["event"].fillna("Not Provided")

# Country
df["country"] = df["country"].fillna("Nepal")
df["country"] = df["country"].str.replace("['Nepal']", "Nepal", regex=False)

df["covered"] = df["covered"].fillna("Not Provided")

# Extract creation date and time
df["creation_date"] = df["created"].str.extract(r"(\d+-\d+-\d+)T")
df["creation_time"] = df["created"].str.extract(r"T(\d+:\d+:\d+)")
df["creation_time_zone"] = df["created"].str.extract(r"([+-]\d{2}:\d{2}|Z)$")

df["creation_date"] = df["creation_date"].fillna("Not Provided")
df["creation_time"] = df["creation_time"].fillna("Not Provided")
df["creation_time_zone"] = df["creation_time_zone"].fillna("Not Provided")

df.drop(columns="created", inplace=True)
df.drop(columns="id", inplace=True)

# Damage information
df["damage_date"] = df["damage_date"].fillna("Not Provided")
df["damage_event"] = df["damage_event"].fillna("Not Provided")

df["damage_type"] = df["damage_type"].fillna("not provided")
df["damage_type"] = df["damage_type"].str.title()

df["damaged_building"] = df["damaged_building"].fillna("not provided")
df["damaged_building"] = df["damaged_building"].str.title()

df["depth"] = df["depth"].fillna("Not Provided")

# Destroyed features
df["destroyed_amenity"] = df["destroyed_amenity"].fillna("Not Provided")
df["destroyed_amenity"] = df["destroyed_amenity"].str.title()
df["destroyed_amenity"] = df["destroyed_amenity"].str.replace("_", " ")

df["destroyed_bridge"] = df["destroyed_bridge"].fillna("not provided")
df["destroyed_bridge"] = df["destroyed_bridge"].str.title()

df["destroyed_building"] = df["destroyed_building"].fillna("Not Provided")
df["destroyed_building"] = df["destroyed_building"].str.title()

df["destroyed_highway"] = df["destroyed_highway"].fillna("not provided")
df["destroyed_highway"] = df["destroyed_highway"].str.title()

df.drop(columns="is_in", inplace=True)

df["destroyed_waterway"] = df["destroyed_waterway"].fillna("not provided")
df["destroyed_waterway"] = df["destroyed_waterway"].str.title()

# Difficulty and district
df["difficulty"] = df["difficulty"].fillna("not provided")
df["difficulty"] = df["difficulty"].str.title()

df["district"] = df["district"].fillna("not provided")
df["district"] = df["district"].str.title()

# Extract due date and time
due_original = df["due_date"]

df["due_date"] = due_original.str.extract(r"(\d+-\d+-\d+)T")
df["due_time"] = due_original.str.extract(r"T(\d+:\d+:\d+)")
df["due_time_zone"] = due_original.str.extract(r"([+-]\d{2}:\d{2}|Z)$")

df["due_date"] = df["due_date"].fillna("Not Provided")
df["due_time"] = df["due_time"].fillna("Not Provided")
df["due_time_zone"] = df["due_time_zone"].fillna("Not Provided")

df["emergency"] = df["emergency"].fillna("Not Provided")

df["emergency_helipad"] = df["emergency_helipad"].fillna("not provided")
df["emergency_helipad"] = df["emergency_helipad"].str.title()

df["end_date"] = df["end_date"].fillna("Not Provided")

df["feature_type"] = df["feature_type"].fillna("not provided")
df["feature_type"] = df["feature_type"].str.title()

df["bridge"] = df["bridge"].str.title()

df["healthcare"] = df["healthcare"].fillna("Not Provided")
df["healthcare_speciality"] = df["healthcare_speciality"].fillna("Not Provided")

# Highway
df["highway"] = df["highway"].fillna("Not Provided")
df["highway"] = df["highway"].str.title()

# Land use
df["landuse"] = df["landuse"].fillna("Not Provided")
df["landuse"] = df["landuse"].str.title()

# Extract last updated date and time
df["last_updated_date"] = df["last_updated"].str.extract(r"(\d+-\d+-\d+)T")
df["last_updated_time"] = df["last_updated"].str.extract(r"T(\d+:\d+:\d+)")
df["last_updated_time_zone"] = df["last_updated"].str.extract(r"([+-]\d{2}:\d{2}|Z)$")

df["last_updated_date"] = df["last_updated_date"].fillna("Not Provided")
df["last_updated_time"] = df["last_updated_time"].fillna("Not Provided")
df["last_updated_time_zone"] = df["last_updated_time_zone"].fillna("Not Provided")

df.drop(columns="last_updated", inplace=True)

df["layer"] = df["layer"].fillna("Not Provided")

# Leisure
df["leisure"] = df["leisure"].fillna("Not Provided")
df["leisure"] = df["leisure"].str.title()

df["length_m"] = df["length_m"].fillna("Not Provided")

# Location
df["location"] = df["location"].str.title()
df["location"] = df["location"].fillna("Not Provided")

# Man-made features
df["man_made"] = df["man_made"].fillna("Not Provided")
df["man_made"] = df["man_made"].str.replace("_", " ")
df["man_made"] = df["man_made"].str.title()

df["mapping_types"] = df["mapping_types"].fillna("Not Provided")
df["maxweight"] = df["maxweight"].fillna("Not Provided")
df["municipality"] = df["municipality"].fillna("Not Provided")

# Natural features
df["natural"] = df["natural"].fillna("Not Provided")
df["natural"] = df["natural"].str.title()

df["natural_class"] = df["natural_class"].fillna("Not Provided")
df["natural_class"] = df["natural_class"].str.title()

df["network"] = df["network"].fillna("Not Provided")

# Opening hours
df["open_days"] = df["opening_hours"].str.extract(r"(\w+-\w+)")
df["open_time"] = df["opening_hours"].str.findall(r"(\d+:\d+-\d+:\d+)")

df["open_days"] = df["open_days"].str.replace("Su", "Sunday")
df["open_days"] = df["open_days"].str.replace("Mo", "Monday")
df["open_days"] = df["open_days"].str.replace("Th", "Thursday")
df["open_days"] = df["open_days"].str.replace("Fr", "Friday")

df["open_days"] = df["open_days"].fillna("Not Provided")
df["open_time"] = df["open_time"].fillna("Not Provided")
df["opening_hours"] = df["opening_hours"].fillna("Not Provided")

# Operator
df["operator"] = df["operator"].fillna("not provided")
df["operator"] = df["operator"].str.title()


# %%
# saving the cleaned master file to clean_folder_path
df.to_csv(CLEAN_MASTER_NEPAL_PATH, index=False)
