from pathlib import Path
import re
import requests
import pandas as pd
from bs4 import BeautifulSoup
from io import StringIO

PISA = "https://www.oecd.org/en/publications/pisa-2022-results-volume-i_53f23881-en/full-report/overview-of-performance-trends_ae540546.html"
POLICY = "https://www.oecd.org/en/publications/education-policy-outlook-2025_c3f402ba-en/full-report/early-to-mid-adolescence_71fd1f44.html"
COUNTRIES = set("Australia|Austria|Belgium|Canada|Chile|Colombia|Costa Rica|Czech Republic|Denmark|Estonia|Finland|France|Germany|Greece|Hungary|Iceland|Ireland|Israel|Italy|Japan|Korea|Latvia|Lithuania|Luxembourg|Mexico|Netherlands|New Zealand|Norway|Poland|Portugal|Slovak Republic|Slovenia|Spain|Sweden|Switzerland|Türkiye|United Kingdom|United States".split("|"))

def soup(url):
    r = requests.get(url, timeout=90, headers={"User-Agent":"EducationPolicyResearchPrototype/0.1"})
    r.raise_for_status()
    return BeautifulSoup(r.text, "html.parser")

def outcomes():
    rows = []
    for h in soup(PISA).find_all(["h2","h3","h4","h5"]):
        m = re.search(r"Snapshot of mathematics, reading and science results for (.+)", h.get_text(" ",strip=True))
        if not m or m[1] not in COUNTRIES:
            continue
        table = h.find_next("table")
        if table is None:
            continue
        for tr in table.find_all("tr"):
            cells = [x.get_text(" ",strip=True) for x in tr.find_all(["td","th"])]
            if len(cells) < 4:
                continue
            y = re.fullmatch(r"PISA\s+(2015|2018|2022)",cells[0])
            if not y:
                continue
            def score(s):
                match = re.match(r"^(\d{3})(?:\*|\s|$)",s)
                return int(match[1]) if match else None
            rows.append([m[1],int(y[1]),*[score(s) for s in cells[1:4]],PISA])
    df = pd.DataFrame(rows,columns=["country","year","mathematics","reading","science","source"])
    if df.empty or df.duplicated(["country","year"]).any():
        raise ValueError("Unexpected source structure; review HTML")
    print("Country coverage:",len(set(df.country)),"/38; missing:",sorted(COUNTRIES-set(df.country)))
    return df

def policies():
    for table in soup(POLICY).find_all("table"):
        df = pd.read_html(StringIO(str(table)))[0]
        if len(df.columns)==4 and "Policy title" in str(df.columns):
            df.columns=["country","reported_year","policy","reference"]
            df["country"]=df.country.ffill().replace({"Czechia":"Czech Republic"})
            df=df[df.country.isin(COUNTRIES)].copy()
            df["source"]=POLICY
            df["validation_status"]="needs review"
            if not df.empty:
                return df
    raise ValueError("Policy annex not found; inspect source")

if __name__=="__main__":
    Path("data").mkdir(exist_ok=True)
    outcomes().to_csv("data/outcomes.csv",index=False)
    policies().to_csv("data/policies.csv",index=False)
