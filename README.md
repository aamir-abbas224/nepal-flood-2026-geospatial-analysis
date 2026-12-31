# Nepal Flood 2026: Humanitarian Geospatial Data Analysis

- [Nepal Flood 2026: Humanitarian Geospatial Data Analysis](#nepal-flood-2026-humanitarian-geospatial-data-analysis)
  - [Quick Overview \& Findings](#quick-overview--findings)
  - [Overview](#overview)
  - [Research Objectives](#research-objectives)
  - [Project Structure](#project-structure)
  - [Data Sources](#data-sources)
  - [Tools and Technologies](#tools-and-technologies)
    - [Installation](#installation)
    - [How to Run](#how-to-run)
  - [Data Processing](#data-processing)
  - [Exploratory Data Analysis](#exploratory-data-analysis)
    - [Data Constraint Graph](#data-constraint-graph)
    - [Infrastructure Damage/Destroyed Graph](#infrastructure-damagedestroyed-graph)
    - [Amenities Recorded](#amenities-recorded)
  - [Key Findings](#key-findings)
  - [Limitations and Challenges](#limitations-and-challenges)
  - [Conclusion](#conclusion)
  - [Future Work](#future-work)
  - [Updates](#updates)

---

## Quick Overview & Findings

* **What this project is:** An exploratory analysis of humanitarian geospatial data (from OSM, Overture Maps, NAXA, and field reports) covering the August 2026 Bhote Koshi and Trishuli floods in Nepal.
  
* **Why I changed the approach:** I originally planned to use anomaly detection (ML) to predict heavily affected areas. After checking the dataset, I found over
**90% missing values** in key columns, so I pivoted to Exploratory Data Analysis (EDA) to audit data quality instead of forcing a model on incomplete data.

* **Key Findings:**
  * **Missing data:** More than 90% of rows are missing population and structural details, making it impossible to estimate how many people were affected.
    
  * **200m buffer zone:** The dataset includes a 200-metre buffer outside the actual flood area, so being listed in the dataset doesn't mean a building or bridge
 was actually flooded.
    
  * **Outdated entries:** Some records don't match the August 26, 2026 flood timeline and appear to be older map data.
  
* **Code Setup:** Organized into modular Python scripts (`src/`) and notebooks (`notebooks/`) using `pathlib` with no hardcoded file paths.
  
---

## Overview

This project explores geospatial data associated with the 2026 Nepal floods, focusing on infrastructure, reported damage, and the availability and reliability of humanitarian mapping data.

The analysis uses geographic datasets published by the Humanitarian OpenStreetMap Team (HOT) through the Humanitarian Data Exchange (HDX). These datasets contain information about infrastructure and geographic features within the flood-affected region and its surrounding areas.

Using Python and libraries such as Pandas, NumPy, and Matplotlib, the project involves extracting, cleaning, transforming, and exploring the available data to identify patterns, assess data completeness, and understand the limitations of the available information.

---

## Research Objectives

Initially, the objective was to apply Machine Learning algorithms such as anomaly detection to analyze the integrity and to also predict which areas are affected the most and require urgent humanitarian support.

Due to limitation in the **dataset**, it was later reduced to exploratory analysis(EDA) to eventually extract and provide as much as relevant and important information as possible.

The project is organized into three main directories and three supporting files.

---

## Project Structure

The project is organized into the following directories and supporting files:

| Directory/File | Purpose |
|---|---|
| `src/` | Contains Python modules for data validation and exploratory data analysis. |
| `notebooks/` | Contains Jupyter notebooks for data validation and master dataset exploration. |
| `Outputs/Visualization/` | Stores generated visualizations used in the analysis and README. |
| `data/` | Stores raw, cleaned, and transformed datasets locally. Excluded from version control through `.gitignore`. |
| `.gitignore` | Specifies files and directories excluded from Git version control. |
| `README.md` | Documents the project overview, methodology, findings, and execution instructions. |
| `LICENSE` | Defines the terms under which the project can be used and distributed.

---

## Data Sources

The project uses datasets published by the Humanitarian OpenStreetMap Team (HOT) through the Humanitarian Data Exchange (HDX).

link : **https://data.humdata.org/dataset/hot_flood_npl**

The datasets available on the source link are a mix of `JSON` & `CSV` files. The `JSON` files have been converted to `CSV` for consistency.

Primary Dataset: Nepal Flood 2026 – Flood Affected Area, Bhote Koshi and Trishuli

The dataset provides geospatial information covering the flood-affected region and its surrounding areas in Nepal. It includes multiple geographic layers representing infrastructure, facilities, bridges, waterways, and other mapped features.

The data incorporates information from several sources, including:

1. OpenStreetMap (OSM)
2. Overture Maps
3. NAXA
4. Volunteer field reports

The available layers include infrastructure information, bridge damage assessments, education and health facilities, financial services, hydropower, and settlement information.

Important data consideration: The geographic area covered by the dataset includes the observed flood extent and a surrounding 200-metre buffer, as specified in the source dataset documentation. Therefore, the presence of a feature in the dataset does not necessarily mean that it was directly affected by flooding or sustained damage.

---

## Tools and Technologies

The project was developed using *Python and Jupyter Notebook*, with the following libraries:

| Tool / Library | Version | Purpose |
|---|---|---|
| Python | 3.11.9 | Core programming language |
| Pandas | 3.0.6 | Data manipulation, cleaning, and analysis |
| NumPy | 2.4.6 | Numerical operations and handling missing values |
| Matplotlib | 3.10.8 | Data visualizations and plotting |
| Requests | 2.34.2 | Downloading datasets from online sources |
| JSON | Standard Library | Reading and processing JSON-formatted data |
| Pathlib | Standard Library | File and directory management |
| ruff | 0.17.5 | Formatting & linting |
| Glob | Standard Library | Locating and accessing files using patterns |


**Development Environment:** Jupyter Notebook (updated folder structure and added .py files in `src`)

---

### Installation

```bash
git clone https://github.com/aamir-abbas224/nepal-flood-2026-geospatial-analysis.git
cd nepal-flood-2026-geospatial-analysis
pip install -r requirements.txt
```
---

### How to Run

1. Open notebooks/data_validation.ipynb and run the cells to inspect the dataset structure, data types, missing values, duplicate records, and validation results.

2. Open notebooks/master_data_eda.ipynb and run the cells to explore the consolidated master dataset, examine patterns, and reproduce the visualizations.

Note: The datasets are excluded from version control and must be obtained separately from the original data source. Ensure they are placed in the expected local data/ directory structure before running the notebooks.

---

## Data Processing

The data processing was carried out in multiple stages, starting with downloading the original datasets and eventually preparing them for analysis.

1.*Data Extraction*

The project follows a structured data preparation and analysis workflow, consisting of the following stages:

1. **Data Organization**

Raw, cleaned, and transformed datasets are maintained locally under the data/ directory. These files are excluded from Git version control.

2. **Data Validation**

The validation workflow examines dataset structure, column consistency, missing values, duplicate records, data types, and other relevant quality checks.

3. **Data Preparation**

The consolidated master dataset is prepared for exploratory analysis, with validation checks used to identify potential inconsistencies and data quality limitations.

4. **Exploratory Analysis**

The prepared dataset is examined to understand infrastructure records, reported damage, attribute completeness, and the distribution of available information.

The supporting Python modules are maintained in `src/`, while the corresponding workflows and analysis are documented in the Jupyter notebooks under `notebooks/`.

---

## Exploratory Data Analysis

After initial review and completion of master dataset. exploratory analysis was performed on it. The objective as stated was to apply ML techniques eventually but it was discovered that due to data constraints it won't be able to produce any meaningful results.

Below graphs provide the constraints as mentioned above:

---

### Data Constraint Graph

Identifying inconsistencies, incomplete attributes, and limitations that could affect further analysis

![Missing Data Percentage](Outputs/Visualization/pct_missing_data.png)

The objective was shifted to explore the available data , understand the distribution of different kinds of infrastructure , examine the damaged/destroyed buildings, amenities and identify the gaps in the available information.

### Infrastructure Damage/Destroyed Graph

The graph shows the damaged/destroyed infrastructure affected by the floods.

![Damage/Destroyed Assessment Distribution](Outputs/Visualization/destruction_assessment.png)

### Amenities Recorded

![Amenities Recorded Distribution](Outputs/Visualization/amenities_recorded.png)

---

## Key Findings

The exploratory analysis revealed several observations about the available datasets:

1. *Missing Information*: Several important attributes across the dataset contain a significant number of missing values, limiting the extent to conclude anything confidently.

2. *Infrastructure Records*: The dataset contains different types of mapped infrastructure and facilities, including bridges, buildings, schools, hospitals, financial services, and other amenities.

3. *Damage* *Reporting*: Although the dataset includes records marked as Standing, Damaged, and Destroyed, the availability of supporting information varies considerably across infrastructure types.

4. *Population* *Information*: Population data is extremely limited, making it unsuitable for estimating the number of people affected by the floods.

5. *Geographic Information*: The dataset covers the observed flood extent and its surrounding 200-metre buffer. Therefore, geographic inclusion alone cannot establish whether a feature was directly affected by flooding.

These observations highlight both the value of the available humanitarian mapping data and the limitations that need to be considered when interpreting its contents.

---

## Limitations and Challenges

1. Missing Values: Several data attributes had missing-value percentages of 90% or above. This created considerable limitations for both machine learning implementation and drawing meaningful conclusions from the available information.

2. Incomplete Information: Even where information was available, important corresponding attributes were often missing. This made it difficult to establish the condition of certain infrastructure features or draw reliable conclusions.

3. Limited Population Data: The available population information was insufficient to estimate how many people were affected by the floods, assess the broader impact on communities, or determine humanitarian support requirements.

4. Data Collection and Temporal Relevance: It was observed that some records and their associated information did not necessarily correspond to the August 26, 2026 flood event or its immediate aftermath. This raised questions about the temporal relevance and consistency of the available information.

These limitations affected the scope of the analysis and highlighted the importance of understanding data quality and context before drawing conclusions.

---

## Conclusion

This project provided an opportunity to work with real-world humanitarian geospatial data and understand the challenges involved in processing and analyzing it.

Although the initial objective was to explore machine learning applications, the available data did not provide sufficient information to support reliable predictive analysis. The focus was therefore shifted towards exploratory data analysis to examine the available infrastructure records, reported damage, and overall data quality.

The analysis highlighted the importance of data completeness, consistency, and relevance when working with datasets. While the available information provided some insight into infrastructure and reported damage within the mapped region, it was not sufficient to establish the full extent of flood impacts or determine humanitarian needs reliably.

Overall, the project helped establish a foundation for further analysis and demonstrated the importance of understanding the data before attempting to build predictive models.

---

## Future Work

The `coordinates` and `geometry_type` columns were left untouched. Working with them would require a Python library such as [Folium](https://python-visualization.github.io/folium/), which is a powerful geospatial visualizations library used to create interactive web maps .

Soon to be added : a application dashboard using `Streamlit` for instant analysis and viewing of my work.

---

## Updates
**Version 1.0**
- Restructured the project directories.
- Refactored the code and removed hardcoded directory paths.
- Added supporting Python modules under `src/`.
- Added .gitattributes to fix `.png` images
- Added `requirements.txt` for easier environment setup.

**Version 1.1**
- Refactored data-cleaning logic into reusable, independent functions.
- Added strict type/column & dataset validation and descriptive error messages.
- Fixed pipeline execution flow for combining and saving the master dataset.
