# MDIS에서 받은 2022~2026년 상반기 A형 데이터 ZIP을 이 코드와 같은 폴더에 둔다.
from pathlib import Path
from zipfile import ZipFile
import pandas as pd

folder = Path(__file__).resolve().parent
regions = {11:"서울", 21:"부산", 22:"대구", 23:"인천", 24:"광주", 25:"대전",
           26:"울산", 29:"세종", 31:"경기", 32:"강원", 33:"충북", 34:"충남",
           35:"전북", 36:"전남", 37:"경북", 38:"경남", 39:"제주"}
columns = {"조사연월":"month", "근무사업체소재지코드":"place", "종사상지위코드":"status",
           "최근3개월_월평균급여":"pay", "조사대상주간_주업근무시간수":"hours", "시군구가중값":"weight"}

def median(group):
    # 낮은 시급부터 가중치를 더해 전체의 절반에 처음 도달하는 시급을 찾는다.
    group = group.sort_values("hourly")
    halfway = group["weight"].sum() / 2
    return group.loc[group["weight"].cumsum() >= halfway, "hourly"].iloc[0]

rows = []
counts = []
archive = next(folder.glob("*데이터.zip"))
with ZipFile(archive) as z:
    for name in sorted(z.namelist()):
        if not name.endswith(".csv"):
            continue
        raw = pd.read_csv(z.open(name), usecols=list(columns), encoding="cp949")
        raw = raw.rename(columns=columns)
        month = int(raw["month"].iloc[0])
        assert raw["month"].nunique() == 1 and month % 100 == 4
        year = month // 100
        # 상용·임시·일용 근로자가 주업에서 받은 월급과 주업 근무시간을 짝짓는다.
        employees = raw[raw["status"].isin([1,2,3])].copy()
        employees["region"] = (employees["place"] // 100).map(regions)
        valid = employees[employees["pay"].between(1,9998) & employees["hours"].between(1,168)]
        valid = valid[(valid["weight"] > 0) & valid["region"].notna()].copy()
        valid["hourly"] = valid["pay"] * 10000 / (valid["hours"] * 365 / 7 / 12)
        counts.append([year,len(raw),len(employees),len(valid),sum(valid["region"] != "세종")])
        for city, data in valid.groupby("region"):
            # 주 35시간 이상만 남긴 값은 표본을 바꿔 보는 용도다.
            rows.append([year,city,len(data),median(data),median(data[data["hours"]>=35])])

report = pd.DataFrame(rows,columns=["year","region","n","median","median_35h"])
assert len(report)==5*17 and not report.duplicated(["year","region"]).any()
report.to_csv(folder/"workplace_pay.csv",index=False,encoding="utf-8-sig")
size = pd.DataFrame(counts,columns=["year","total","employees","valid17","matched16"])
size.to_csv(folder/"sample_size.csv",index=False,encoding="utf-8-sig")
print(size)
