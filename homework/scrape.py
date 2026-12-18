import re
import time
from datetime import datetime
from urllib.robotparser import RobotFileParser

import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = "https://en.wikipedia.org/wiki/List_of_Formula_One_World_Drivers%27_Champions"
ROBOTS_URL = "https://en.wikipedia.org/robots.txt"
USER_AGENT = "PIK-homework-scraper/1.0 (educational project)"
DATASET = "f1_champions.csv"
SOURCE = "source.txt"


def check_robots():
    resp = requests.get(ROBOTS_URL, headers={"User-Agent": USER_AGENT}, timeout=15)
    resp.raise_for_status()
    parser = RobotFileParser()
    parser.parse(resp.text.splitlines())
    return parser.can_fetch(USER_AGENT, URL)


def get_html(url):
    resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=15)
    resp.raise_for_status()
    resp.encoding = "utf-8"
    return resp.text


def clean(text):
    text = re.sub(r"\[.*?\]", "", text)
    return text.replace("\xa0", " ").strip()


def cell_text(td):
    return clean(td.get_text(" ", strip=True))


def numbers(td):
    return re.findall(r"\d+(?:\.\d+)?", cell_text(td))


def tyre_names(td):
    return [a["title"].split()[0] for a in td.find_all("a")]


def parse_row(tds):
    clinched = numbers(tds[12])
    return {
        "season": int(numbers(tds[0])[0]),
        "driver": cell_text(tds[1]),
        "nationality": tds[1].find("img")["alt"],
        "age": int(numbers(tds[2])[0]),
        "chassis": [cell_text(tds[3])],
        "engine": [cell_text(tds[4])],
        "tyres": tyre_names(tds[5]),
        "constructor_title": tds[3].find("b") is not None,
        "poles": int(numbers(tds[6])[0]),
        "wins": int(numbers(tds[7])[0]),
        "podiums": int(numbers(tds[8])[0]),
        "fastest_laps": int(numbers(tds[9])[0]),
        "points": float(numbers(tds[10])[0]),
        "pct_points": float(numbers(tds[11])[0]),
        "clinched_round": int(clinched[0]),
        "total_rounds": int(clinched[1]),
        "rounds_remaining": int(numbers(tds[13])[0]),
        "margin": float(numbers(tds[14])[0]),
        "pct_margin": float(numbers(tds[15])[0]),
    }


def parse_table(html):
    soup = BeautifulSoup(html, "html.parser")
    table = soup.select("table.wikitable")[1]
    records = []
    for tr in table.find_all("tr"):
        tds = tr.find_all("td")
        if len(tds) == 16:
            records.append(parse_row(tds))
        elif len(tds) == 3:
            records[-1]["chassis"].append(cell_text(tds[0]))
            records[-1]["engine"].append(cell_text(tds[1]))
            records[-1]["tyres"] += tyre_names(tds[2])
    return records


def make_dataset(records):
    df = pd.DataFrame(records)
    df["n_constructors"] = df["chassis"].apply(len)
    df["n_tyre_suppliers"] = df["tyres"].apply(lambda x: len(set(x)))
    for col in ("chassis", "engine", "tyres"):
        df[col] = df[col].apply(lambda x: ", ".join(dict.fromkeys(x)))
    df["constructor_title"] = df["constructor_title"].astype("boolean")
    df.loc[df["season"] < 1958, "constructor_title"] = pd.NA
    df["decade"] = df["season"] // 10 * 10
    df["win_share"] = (df["wins"] / df["total_rounds"]).round(3)
    return df


def main():
    if not check_robots():
        print("robots.txt запрещает загрузку страницы")
        return
    time.sleep(1)
    html = get_html(URL)
    collected = datetime.now().strftime("%Y-%m-%d %H:%M")
    df = make_dataset(parse_table(html))
    df.to_csv(DATASET, index=False, encoding="utf-8")
    with open(SOURCE, "w", encoding="utf-8") as f:
        f.write(f"source: {URL}\ncollected: {collected}\n")
    check = pd.read_csv(DATASET)
    print(f"Источник: {URL}")
    print(f"Дата сбора: {collected}")
    print(f"Записей: {len(df)}, столбцов: {df.shape[1]}")
    print(f"Проверка CSV: строк {len(check)}, столбцов {check.shape[1]}")
    print(df[["season", "driver", "nationality", "chassis", "wins", "points"]].head().to_string(index=False))


if __name__ == "__main__":
    main()
