# %%
import pandas as pd
import requests
import json
from pathlib import Path
import numpy as np
from pandas.errors import EmptyDataError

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

    if  not isinstance(pos,int) or isinstance(pos, bool):
        raise ValueError(f"Invalid argument for pos, got {type(pos)}")

    if pos < 0 or pos >= len(links):
        return f"Invalid/Out of range: {pos}"

    key = list(links.keys())

    return links.get(key[pos], "Not found")

# %%
get_key(links, 1)

# %%
def get_link_data(link: str):
    """For sending request and extracting json data from provided link

    Args:
        link (str): a valid link address

    Returns:
        Any: This may return a dictionary , list , string or any combination combined
    """
    res = requests.get(link)

    if res.status_code == 200:
        print("Success from site data status code!")

        return res.json()

    else:
        return f"Request failed with status code : {res.status_code}"

# %%
def get_files(filename: dict) -> None:
    """A helper function to send request to each link and get json files and saves them to 'NEPAL_FLOOD_DATA'

    Args:
        filename (dict): a dictionary containing links
    """
    NEPAL_FLOOD_DATA.mkdir(parents=True, exist_ok=True)

    for name, link in filename.items():
        # download the data
        raw_data = get_link_data(link)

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

    """
    try:
        files = get_files(link)  # calling get file function
        return files

    except Exception as e:
        print(f"Unexpected Error occurred while saving {e}")

# %%
def get_all_file():
    """A helper function that extracts data and saves them"""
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
"fetch_files(links)"
"files = get_all_file()"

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
                "geometry_type": geometry.get("type", np.nan),
                "coordinates": geometry.get("coordinates", np.nan),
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
# all_clean_files = data_transforming_pipeline(files)

# %%
def save_to_clean(link: dict = links) -> str | None:
    """_summary_

    Args:
        link (dict): a dict of links . Default to Links

    Raises:
        TypeError: if link is not an instance of dict

    Returns:
        str | None: None if np arg for link is given  else a message of completion
    """
    if not link:
        return None

    if not isinstance(link, (dict)):
        raise TypeError(
            f"Invalid arg for links! Got {type(links).__name__}, expected dict."
        )

    CLEAN_FOLDER_PATH.mkdir(parents=True, exist_ok=True)

    for raw in link:
        clean_name = raw.replace(" ", "_")

        transformed_path = TRANSFORMED_FOLDER / f"transformed_{clean_name}.csv"
        cleaned_path = CLEAN_FOLDER_PATH / f"cleaned_{clean_name}.csv"

        if not transformed_path.exists():
            print(f"Warning: {transformed_path} not found. Skipping.")
            continue

        df = pd.read_csv(transformed_path)
        df.to_csv(cleaned_path, index=False, encoding="utf-8")

    return f"File saved"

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
class MissingColumnError(Exception):
    pass

# %%
def validate_dataframe(dataset: pd.DataFrame):
    if not isinstance(dataset, pd.DataFrame):
        raise TypeError(
            f"Invalid type for dataset! got {type(dataset).__name__}, expected Dataframe"
        )

    if dataset.empty:
        raise EmptyDataError(f"the provided {dataset} is empty!")

# %%
def fill_name_column(
    dataset: pd.DataFrame,
    fill_in: str = "name",
    column_names: list[str] = ["name_latin", "name_en", "name_ne"],
    in_place: bool = False,
) -> pd.DataFrame:
    """This function fills the "name" column in the dataset with the column_names provided.

    Args:
        dataset (pd.DataFrame): a pandas dataframe
        fill_in (str, optional): The target column to fill in with column_names. Defaults to "name".
        column_names (list[str], optional): the columns value to be filled into 'fill_in'. Defaults to ['name_latin',"name_en","name_ne"].
        in_place (bool, optional): To alter the dataset in memory just like "inplace". Defaults to False.

    Raises:
        TypeError: If "fill_in" is not string, column_names is not a list or in_place is not a bool
        MissingColumnError (custom error): If the "fill_in" column is not available in the dataset provided
    """
    validate_dataframe(dataset)

    if fill_in not in dataset.columns:
        raise MissingColumnError(
            f"The provided column {fill_in} does not exits in the {dataset}"
        )

    if not isinstance(fill_in, str):
        raise TypeError(
            f'Invalid arg for "fill_in" provided! got {type(fill_in)} expected str '
        )

    if not isinstance(column_names, list):
        raise TypeError(
            f"Invalid arg provided for 'column_names', got {type(column_names).__name__}"
        )

    if not isinstance(in_place, bool):
        raise TypeError(
            f'Invalid arg for "in_place" provided! got {type(in_place)} ,expected bool '
        )

    for names in column_names:
        dataset[fill_in] = dataset[fill_in].fillna(dataset[names])

    dataset.drop(columns=column_names, inplace=in_place)

    return dataset

# %%
def fill_data(
    dataset: pd.DataFrame,
    column_name: list = [
        "adm0_pcode",
        "adm0_name",
        "adm1_pcode",
        "adm1_name",
        "adm2_pcode",
        "adm2_name",
        "adm3_pcode",
        "adm3_name",
    ],
) -> str:
    """Fills the provided columns with "Not Applicable" in the given dataset

    The function returns a message if dataset is empty !

    Args:
        dataset (pd.DataFrame): a pandas dataframe
        column_name (list, optional): The list of column names. Defaults to ["adm0_pcode","adm0_name","adm1_pcode","adm1_name","adm2_pcode","adm2_name","adm3_pcode","adm3_name"].

    Raises:
        TypeError: If dataset is not pandas dataframe and if or column_name is not a list

    Returns:
        str: a message of completion
    """

    validate_dataframe(dataset)

    if not isinstance(column_name, list):
        raise TypeError(
            f"Unexpected arg provided for column_name, got {type(column_name).__name__}"
        )

    for names in column_name:
        if names not in dataset.columns:
            print(f"Warning: {names} not found. Skipping.")
            continue

        dataset[names] = dataset[names].fillna("Not Applicable")

    return f"Operation completed"

# %%
"""# the below code is to check the origin of a specific column in the master data
# the purpose of finding the source is to determine and make better judgement of handling a specific column

header_list = [col for col in df.columns]

target_num = 10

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
    print("No such column was found in any transformed files")"""

# %%
def search_column_origin(
    dataset: pd.DataFrame, target: int, path: Path = TRANSFORMED_FOLDER
) -> dict[str, list[str]]:
    """This function searches the provided column as integer value from the dataset being used/provided

    Args:
        dataset (pd.DataFrame): a pandas dataframe
        target (int): an integer value of the dataset column. please note that it starts from 0
        path (Path, optional): the path containing csv to search the column. Defaults to TRANSFORMED_FOLDER.

    Raises:
        TypeError: if path is not Path(pathlib) or if target is not an integer value
        IndexError: if target value is less than 0 or greater or equal to length of columns in dataset

    Returns:
        dict[str,list[str]]: dict = {'column name' : [list of file names]}
    """

    validate_dataframe(dataset)

    if not isinstance(target, int) or target < 0:
        raise TypeError(
            f"Invalid arg for target provided! got {type(target).__name__}, expected int"
        )

    header_list = list(dataset.columns)

    if target < 0 or target >= len(header_list):
        raise IndexError(
            f"Target index {target} out of range (0 to {len(header_list) - 1})."
        )

    if not isinstance(path, Path):
        raise TypeError(
            f"Invalid arg for path provided, got {type(path)} expected Path"
        )

    target_col = header_list[target]

    all_csv = path.glob("*.csv")

    search = {}

    for path in all_csv:
        if "MASTER" in path.stem.upper():
            continue

        columns = pd.read_csv(
            path, nrows=0
        ).columns  # nrows : tells pandas to read only column header and not rows

        if target_col in columns:
            clean_name = path.stem.replace("_", " ").title()
            search.setdefault(target_col, []).append(clean_name)

    return search

# %%
search_column_origin(df, 10)

# %%
def clean_dataset(
    dataset: pd.DataFrame,
    plain_not_provided: list[str] = [
        "was_building_levels",
        "total_contributors",
        "project_url",
        "source",
        "rooms",
        "province",
        "priority",
        "population",
        "phone",
        "percent_validated",
        "percent_mapped",
        "active_mappers",
        "addr_full",
        "addr_housenumber",
        "area_sq_km",
        "beds",
        "blockage",
        "capacity_persons",
        "covered",
        "damage_date",
        "damage_event",
        "depth",
        "emergency",
        "end_date",
        "healthcare",
        "healthcare_speciality",
        "layer",
        "length_m",
        "mapping_types",
        "maxweight",
        "municipality",
        "network",
        "opening_hours",
    ],
    not_applicable: list[str] = [
        "adm0_pcode",
        "adm0_name",
        "adm1_pcode",
        "adm1_name",
        "adm2_pcode",
        "adm2_name",
        "adm3_pcode",
        "adm3_name",
        "buffer_meters",
        "capacity_mw",
    ],
    slug_title: list[str] = [
        "waterway",
        "tourism",
        "amenity",
        "bridge_structure",
        "destroyed_amenity",
        "man_made",
    ],
    simple_title: list[str] = [
        "water",
        "tunnel",
        "status_original",
        "status",
        "shop",
        "river",
        "place",
        "operator_type",
        "addr_city",
        "aeroway",
        "building",
        "damage_type",
        "damaged_building",
        "destroyed_bridge",
        "destroyed_building",
        "destroyed_highway",
        "destroyed_waterway",
        "difficulty",
        "district",
        "emergency_helipad",
        "feature_type",
        "highway",
        "landuse",
        "leisure",
        "location",
        "natural",
        "natural_class",
        "operator",
    ],
    drop_cols: list[str] = [
        "name_latin",
        "name_ne",
        "name_en",
        "adm4_pcode",
        "adm4_name",
        "surface",
        "railway",
        "Unnamed: 0.1",
        "Unnamed: 0",
        "changeset_comment",
        "created",
        "last_updated",
        "id",
        "is_in",
    ],
) -> str:
    """Cleans, standardizes missing values, formats text, and drops unused columns in the given dataset.

    Safely skips columns that do not exist in the provided DataFrame and prints a warning.

    Args:
        dataset (pd.DataFrame): A pandas DataFrame to clean in place.
        plain_not_provided (list[str], optional): Columns filled with "Not Provided".
        not_applicable (list[str], optional): Columns filled with "Not Applicable".
        slug_title (list[str], optional): Columns replacing "_" or "-" with spaces, filled with "Not Provided", and Title Cased.
        simple_title (list[str], optional): Columns filled with "Not Provided" and Title Cased.
        drop_cols (list[str], optional): Columns to drop if present.

    Raises:
        TypeError: If dataset is not a valid pandas DataFrame or any column list arg is not a list.

    Returns:
        str: A message of completion.
    """
    validate_dataframe(dataset)

    for arg_name, arg_val in [
        ("plain_not_provided", plain_not_provided),
        ("not_applicable", not_applicable),
        ("slug_title", slug_title),
        ("simple_title", simple_title),
        ("drop_cols", drop_cols),
    ]:
        if not isinstance(arg_val, list):
            raise TypeError(
                f"Unexpected arg provided for {arg_name}, got {type(arg_val).__name__}"
            )

    # 1. Coalesce 'name' from fallback columns
    if "name" in dataset.columns:
        for fallback in ["name_en", "name_latin", "name_ne"]:
            if fallback in dataset.columns:
                dataset["name"] = dataset["name"].fillna(dataset[fallback])
        dataset["name"] = dataset["name"].fillna("Not Provided")
    else:
        print("Warning: name not found. Skipping.")

    # 2. Fill "Not Provided" only
    for col in plain_not_provided:
        if col not in dataset.columns:
            print(f"Warning: {col} not found. Skipping.")
            continue
        dataset[col] = dataset[col].fillna("Not Provided")

    # 3. Fill "Not Applicable"
    for col in not_applicable:
        if col not in dataset.columns:
            print(f"Warning: {col} not found. Skipping.")
            continue
        dataset[col] = dataset[col].fillna("Not Applicable")

    # 4. Replace "_" or "-" with space + Fill "Not Provided" + Title Case
    for col in slug_title:
        if col not in dataset.columns:
            print(f"Warning: {col} not found. Skipping.")
            continue
        dataset[col] = (
            dataset[col]
            .fillna("Not Provided")
            .str.replace(r"[_-]", " ", regex=True)
            .str.title()
        )

    # 5. Fill "Not Provided" + Title Case
    for col in simple_title:
        if col not in dataset.columns:
            print(f"Warning: {col} not found. Skipping.")
            continue
        dataset[col] = dataset[col].fillna("Not Provided").str.title()

    # 6. Special/column specific rules
    if "width" in dataset.columns:
        dataset["width"] = (
            dataset["width"].fillna("Not Provided").str.replace(" m", "", regex=False)
        )
    else:
        print("Warning: width not found. Skipping.")

    if "organisation" in dataset.columns:
        dataset["organisation"] = (
            dataset["organisation"].str.upper().fillna("Not Provided")
        )
    else:
        print("Warning: organisation not found. Skipping.")

    if "access" in dataset.columns:
        dataset["access"] = dataset["access"].fillna("Unspecified")
    else:
        print("Warning: access not found. Skipping.")

    if "addr_street" in dataset.columns:
        dataset["addr_street"] = (
            dataset["addr_street"].str.title().fillna("Not Available")
        )
    else:
        print("Warning: addr_street not found. Skipping.")

    if "bridge" in dataset.columns:
        dataset["bridge"] = dataset["bridge"].fillna("Not Applicable").str.title()
    else:
        print("Warning: bridge not found. Skipping.")

    if "campaign" in dataset.columns:
        dataset["campaign"] = (
            dataset["campaign"]
            .str.replace("2026 Nepal Floods", "Nepal Flood 2026", regex=False)
            .fillna("Nepal Flood 2026")
        )
    else:
        print("Warning: campaign not found. Skipping.")

    if "country" in dataset.columns:
        dataset["country"] = (
            dataset["country"]
            .fillna("Nepal")
            .str.replace("['Nepal']", "Nepal", regex=False)
        )
    else:
        print("Warning: country not found. Skipping.")

    if "changeset_comment" in dataset.columns:
        comment = dataset["changeset_comment"].astype("string")
        dataset["project_id"] = comment.str.extract(r"(\d+)")[0].fillna("Not Provided")
        dataset["event"] = (
            comment.str.extract(r"#(nepal-flood-[\w+]+)")[0]
            .str.replace("-", " ", regex=False)
            .str.title()
            .fillna("Not Provided")
        )
        dataset["action_taken"] = (
            comment.str.extract(r"(Added/updated .+)")[0]
            .str.title()
            .fillna("Not Provided")
        )
    else:
        print("Warning: changeset_comment not found. Skipping.")

    for src_col, prefix in [
        ("created", "creation"),
        ("last_updated", "last_updated"),
        ("due_date", "due"),
    ]:
        if src_col in dataset.columns:
            s = dataset[src_col].astype("string")
            dataset[f"{prefix}_date"] = s.str.extract(r"(\d+-\d+-\d+)T")[0].fillna(
                "Not Provided"
            )
            dataset[f"{prefix}_time"] = s.str.extract(r"T(\d+:\d+:\d+)")[0].fillna(
                "Not Provided"
            )
            dataset[f"{prefix}_time_zone"] = s.str.extract(r"([+-]\d{2}:\d{2}|Z)$")[
                0
            ].fillna("Not Provided")
        else:
            print(f"Warning: {src_col} not found. Skipping.")

    if "opening_hours" in dataset.columns:
        days = dataset["opening_hours"].str.extract(r"(\w+-\w+)")[0]
        for short, full in {
            "Su": "Sunday",
            "Mo": "Monday",
            "Th": "Thursday",
            "Fr": "Friday",
        }.items():
            days = days.str.replace(short, full, regex=False)
        dataset["open_days"] = days.fillna("Not Provided")
        dataset["open_time"] = (
            dataset["opening_hours"]
            .str.findall(r"(\d+:\d+-\d+:\d+)")
            .fillna("Not Provided")
        )
    else:
        print("Warning: opening_hours not found. Skipping.")

    # 7. Drop unused columns safely
    for col in drop_cols:
        if col not in dataset.columns:
            print(f"Warning: {col} not found. Skipping drop.")
            continue
        dataset.drop(columns=[col], inplace=True)

    return "Operation completed"

# %%
clean_dataset(df) # optional args are skipped

# %%
# saving the cleaned master file to clean_folder_path
df.to_csv(CLEAN_MASTER_NEPAL_PATH, index=False)


