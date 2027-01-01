import requests
from datetime import date
import os
from dotenv import load_dotenv
import pandas as pd
from io import StringIO

# consts
OUTPUT_FILE = "first-pass.json"

# default terms: current school year f,w,s
def get_curr_terms():
    today = date.today()
    year_shift = -1 if today.month < 9 else 0
    year_code = (today.year + year_shift) % 100
    year_after_code = (year_code + 1) % 100
    return [f"1{year_code}9", f"1{year_after_code}1", f"1{year_after_code}5"]

term_codes = get_curr_terms()

# get api key
load_dotenv()
UW_API_KEY = os.getenv("UW_API_KEY")

term_dfs: list[pd.DataFrame] = []

for code in term_codes:
    url = f"https://openapi.data.uwaterloo.ca/v3/Courses/{code}"
    term_response = requests.get(url, headers={ "x-api-key" : UW_API_KEY })

    if(term_response.status_code == 200):
        term_df = pd.read_json(StringIO(term_response.text))
        term_dfs.append(term_df)
    else:
        raise Exception(f"failed to load term {code}")
    
print("fetched all 3 terms successfully!", term_codes)

df = pd.concat(term_dfs, ignore_index=True)

# keep only relevant columns
df = df[["associatedAcademicCareer", "subjectCode", "catalogNumber", "title", "description"]]

# drop duplicate course codes (likely due to duplicate courses over 3 terms)
df.drop_duplicates(subset=["subjectCode", "catalogNumber"], keep="last", inplace=True)

# filter out WLU courses and non undergraduate courses
df = df[~df["catalogNumber"].str.endswith("W") & (df["associatedAcademicCareer"] == "UG")]

# remove associatedAcademicCareer as it is no longer needed
df.drop(["associatedAcademicCareer"], axis="columns", inplace=True)

# make a new column combining subject and catalog number
df["courseId"] = df["subjectCode"] + df["catalogNumber"]

# sort by the column
df.sort_values("courseId", inplace=True)

# output to a json
df.to_json(OUTPUT_FILE, orient="records", indent=2)

# completion message
print(f"first pass filtering complete! resulting json found at {OUTPUT_FILE}")