# %% [markdown]
# # 과연 코스피는 거품일까 — 시가총액 상승을 이익과 PER로 나눠 보면
#
# **질문.** 시가총액 저점에서 고점까지(2024년 4분기~2026년 2분기) 코스피 상승은 실제로 늘어난 이익과 PER 상승 중 무엇이 끌어올렸나 — 같은 잣대로 잰 2016~17년 반도체 호황, 2019~21년 유동성 장세와 비교하면?
#
# - **식 하나**: 시가총액 = 이익 × PER → Δln 시가총액 = Δln 이익 + Δln PER. 이익은 **실제로 번 순이익** 하나로 잰다(증권사 컨센서스는 기대치라 판정에 쓰지 않고 상자에서 인용만). 기대가 앞서 반영된 부분은 PER 몫에 들어간다.
# - **국면(숫자를 본 뒤 정한 규칙)**: 그림 1은 세 국면 모두 연간 — 2016→2017, 2019→2021, 2024→2025(연말 시가총액, 그해 한국거래소 집계 상장사 순이익). 그림 2는 이번 국면만 분기 — 2024Q4(직전 분기말 시가총액 저점)→2026Q2(분기말 시가총액 고점).
# - **판정 규칙(숫자를 본 뒤 정함)**: 실제 이익 기준에서 Δln 이익 > Δln PER이면 "이익 증가가 우세", 반대면 "PER 변화가 우세"(산술 분해 비중이지 인과가 아니다 — 감사 G1, v4.7a). 시작점을 1년(분기면 1분기) 옮긴 범위 전체에서 같은 쪽일 때만 단정하고, 아니면 "시작점에 따라 다르다". ECOS PER(그때 공시된 이익 기준)은 "그때 보이던 PER" 참고선이며 판정하지 않는다.
# - 두 이익 기준의 차이는 이익의 정의·범위(금융 포함 여부)·표본·산식·공시 시점이 함께 다른 차이다. "가격이 이익보다 먼저 움직인 폭"으로 읽지 않는다.
# - **금융업 범위(v4.7)**: 이번 국면(그림 2)은 시가총액과 이익을 **둘 다 금융업 제외**로 맞춘다 — 시가총액에서 이익 표와 같은 KIND 금융 판정 회사의 종목별 시가총액(금융위원회 주식시세정보, 우선주 포함)을 뺀다. 그래서 PER 항은 금융업 제외 시가총액 ÷ 금융업 제외 수집 기업 이익(TTM)의 변화다 — 시가총액에는 이익에서 뺀 비12월 결산사·수집 공백 회사가 남아 **기업 표본이 완전히 같지는 않다**(그 크기는 3.1의 `비12월 결산 비금융 시총(조)` 열). 세 국면 연간(그림 1)은 금융업 시가총액 자료(포털 안내상 2020년부터, 이번에는 2024Q3부터만 받음)가 2016·2019년을 덮지 못해 시가총액이 금융업 포함이고, PER 항은 잔차다.
# - **v5 고지(SPEC v7 §5)**: 과거 비교(첫 한 해 분해·두 회사 기여도)의 구간과 읽는 규칙은 탐색 계산으로 값을 본 뒤에 정했다. 겹친 몫을 뺀 2025년 말 값은 값을 내기 전에 읽는 규칙과 문턱을 정했다(코드가 돈 뒤 그 규칙을 바꾸면 이 문장을 지운다). 다만 멈춤 두 곳은 값을 본 뒤 작성자가 정했다 — 업종 칸이 빈 선박투자회사 8곳을 예외로 두고 한계에 적기(장부 L080), 1분기 지연만 둔 줄의 본 시작점이 '차이 작음'이라 '순서는 같다' 문장의 범위를 겹친 몫 빼기까지로 좁히기(장부 L081). 읽는 규칙과 문턱(10%p 이상)은 바꾸지 않았다.
# - **v5.2 고지**: 그림 1b(첫 한 해끼리 견주기 — 보고서 그림 2, 골격 v15 명세·감사 F10)를 더한다. 그림만 바뀌고 key_numbers 값은 v5.1과 같다.
# - **v5.4 그림 이름표**: 수업(11-24) 「키워드 하나로」 권고에 따라 그림 1b·2의 범례·묶음 이름표를 낱말로 줄이고, 정의·기준은 그림 아래 주로 옮겼다(장부 L106). 숫자는 그대로.
# - **v5.3 공개 모드**: 거래소(KRX) 쪽 회사별 원자료(KIND 상장 목록·금융위원회 종목별 시세·결산실적 보도자료 원문·두 회사 시가총액 파일)와 증권사 보고서 원문은 약관·저작권상 공개 저장소에 올리지 않는다(장부 L100·L102). 그 자료가 필요한 칸 9개는 원자료가 있으면 결과를 `data/derived`에 저장하고, 없으면 그 저장분을 불러온다. 증권사 인용은 `quotes/box_excerpts.csv`(인용한 줄만)로 확인한다. 두 모드의 key_numbers.json·그림·표가 같음을 확인했다(2026-11-24).
# - **v5.1 고지**: 금융업 포함(양쪽) 줄의 끝 2025Q4 이익 기여도를 `fin_incl_2025q4`로 낸다(골격 감사 F7, 장부 L091). 참고 값이며 판정 규칙을 붙이지 않는다. 다른 값은 v5와 같다.

# %%
import os, io, re, json, html, time, zipfile, getpass, datetime, hashlib, warnings
import urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
from matplotlib import font_manager

REFETCH = False
RAW = Path("data/raw"); OUT = Path("out"); OUT.mkdir(exist_ok=True)
# 공개 모드(v5.3): 거래소(KRX) 쪽 회사별 원자료(KIND 상장 목록·금융위원회 종목별 시세·결산실적 보도자료·두 회사 시가총액)는
# 약관상 재배포할 수 없어 공개 저장소에 없다. 그 자료가 필요한 칸 9개는 원자료가 있을 때(전체 모드) 결과를 data/derived에
# 저장하고, 없을 때(공개 모드) 그 저장분을 불러온다. 두 모드의 key_numbers.json은 같아야 한다.
DER = Path("data/derived")
PUBLIC = not (RAW / "kind" / "kind_kospi.html").exists()
def ckpt_save(cid, names, slim=None):
    DER.mkdir(parents=True, exist_ok=True)
    g = globals(); keep = {n: (slim[n](g[n]) if slim and n in slim else g[n]) for n in names if n in g}
    pd.to_pickle(keep, DER / f"{cid}.pkl")                      # 불러오기용(정확히 같은 값)
    other = {}
    for n, v in keep.items():                                    # 사람이 읽는 사본: 표는 CSV, 나머지는 JSON
        if isinstance(v, (pd.DataFrame, pd.Series)):   # 대소문자만 다른 이름(q·Q)은 파일이 겹치므로 대문자 쪽에 _를 붙인다
            v.to_csv(DER / f"{cid}_{n}{'_' if n != n.lower() and n.lower() in keep else ''}.csv")
        else: other[n] = sorted(v) if isinstance(v, set) else v
    (DER / f"{cid}.json").write_text(json.dumps(other, ensure_ascii=False, indent=1, default=str))
def ckpt_load(cid):
    return pd.read_pickle(DER / f"{cid}.pkl")
print("모드:", "공개 — 거래소 원자료 대신 data/derived 저장분을 쓴다" if PUBLIC else "전체 — 원자료부터")
TWO = {"005930": "삼성전자", "000660": "SK하이닉스"}
PHASES_A = {"국면 1": (2016, 2017), "국면 2": (2019, 2021), "국면 3": (2024, 2025)}   # 그림 1(연간)
STARTS_A = {"국면 1": [2015, 2016], "국면 2": [2018, 2019, 2020], "국면 3": [2023, 2024]}   # 시작 ±1년(1년짜리 국면은 −1년만)
PHASE_Q = ("2024Q4", "2026Q2"); STARTS_Q = ["2024Q3", "2024Q4", "2025Q1"]                   # 그림 2(분기)
END = pd.Period(PHASE_Q[1], "Q")   # v4.8: 분석 끝점은 2026Q2로 고정. LAST(마지막 완결 분기, 2026Q3)는 종료 시점 민감도·표 1 C에만 쓴다

for f in Path("fonts").glob("*.ttf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({"font.family": "NanumGothic", "axes.unicode_minus": False, "axes.formatter.use_mathtext": False,
                     "figure.dpi": 110, "savefig.dpi": 200})
# FreeSIS 엑셀의 스타일 경고는 stderr로 나와 표 출력 줄에 붙는다(실행 기록에서 행이 빠진 원인) — 이 경고만 끈다
warnings.filterwarnings("ignore", message="Workbook contains no default style", module="openpyxl")
SRC_SHA = hashlib.sha256(Path("notebook_src.py").read_bytes()).hexdigest() if Path("notebook_src.py").exists() else None
def r(v, n=2):
    return None if v is None or (isinstance(v, float) and np.isnan(v)) else round(float(v), n)
print("pandas", pd.__version__, "· notebook_src.py sha256", (SRC_SHA or "없음")[:12])

# %% [markdown]
# ## 1. 수집
# | 자료 | 기관·표 | 방법 |
# |---|---|---|
# | 코스피 월별(종가·시가총액·PER·회전율·거래대금 일평균·회사 수) | 한국은행 ECOS 901Y014 | API |
# | 코스피 일별 종가 | ECOS 802Y001 | API |
# | 상장사 분기 손익·자본(2015~2026) | OpenDART 다중회사 주요계정 `fnlttMultiAcnt` | API |
# | 현재 코스피 상장법인 목록(종목코드·결산월·업종) | 한국거래소 KIND 상장법인목록 | 내려받기(키 없음) |
# | 투자자예탁금(일) | 금융투자협회 FreeSIS 증시자금추이 | 학생이 엑셀로 내려받음(2026-11-01) |
# | 신용거래융자 잔고(일, 유가증권) | 금융투자협회 FreeSIS 신용공여잔고추이 | 학생이 엑셀로 내려받음(2026-11-02) |
# | 상장사 연간 연결 순이익(2016~2024, 같은 표본 전년비) | 한국거래소·상장회사협의회 12월 결산법인 결산실적(기사 원문 인용) | 인용 → CSV |
# | 연결 순이익 합계(바깥 검증, 2024·2025) | 한국거래소 보도자료 「유가증권시장 12월 결산법인 2025사업연도 결산실적」 | PDF → 텍스트 |
# | 삼성전자(보통+우)·SK하이닉스 분기말 시가총액 | DART 주식수 × 분기말 종가 | 계산(보도값 3건 대조) |
# | 코스피 12개월 선행 PER 인용(상자) | 증권사 리포트 12건 | 원문 행 인용 |

# %%
def get_key(env):
    """키는 환경변수 또는 입력창에서만 받는다(파일에 남기지 않음)."""
    return os.environ.get(env) or getpass.getpass(f"{env}: ")

def http(url, key=None, timeout=60):
    try:
        return urllib.request.urlopen(url, timeout=timeout).read()
    except Exception as e:                       # 오류 문구에 키가 섞여 나오지 않게 가린다
        msg = str(e)
        raise RuntimeError(msg.replace(key, "***") if key else msg) from None

MANIFEST = RAW / "manifest.json"
manifest = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
def stamp(name, **info):
    prev = manifest.get(name, {})                                        # v4.10: 처음 받은 날을 덮어쓰지 않는다(다시 실행한 날은 checked)
    manifest[name] = {"retrieved": prev.get("retrieved", datetime.date.today().isoformat()), **info, "checked": datetime.date.today().isoformat()}
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=1))

ECOS = {  # 이름: (표, 주기, 시작, 끝, 항목)
    "kospi_close":    ("901Y014", "M", "200401", "202609", "1070000"),
    "kospi_mcap":     ("901Y014", "M", "200401", "202609", "1040000"),
    "kospi_per":      ("901Y014", "M", "200401", "202609", "1110000"),
    "kospi_turnover": ("901Y014", "M", "200401", "202609", "1090000"),
    "kospi_tv_daily": ("901Y014", "M", "200401", "202609", "1060200"),
    "kospi_firms":    ("901Y014", "M", "200401", "202609", "1010000"),
    "kospi_daily":    ("802Y001", "D", "20000101", "20261030", "0001000"),
}

def fetch_ecos(key, table, cycle, a, b, item, out):
    rows, s = [], 1
    while True:
        u = (f"https://ecos.bok.or.kr/api/StatisticSearch/{urllib.parse.quote(key)}/json/kr/"
             f"{s}/{s + 9999}/{table}/{cycle}/{a}/{b}/{item}")
        part = json.loads(http(u, key)).get("StatisticSearch", {})
        got = part.get("row", [])
        rows += got
        if len(got) < 10000:
            break
        s += 10000
    if not rows:
        raise RuntimeError(f"ECOS {table} {item}: 행 없음")
    pd.DataFrame({"TIME": [r["TIME"] for r in rows], "VALUE": [float(r["DATA_VALUE"]) for r in rows]}).to_csv(out, index=False)
    stamp(out.name, source=f"ECOS {table}/{cycle}/{item}", rows=len(rows), item=rows[0].get("ITEM_NAME1"), unit=rows[0].get("UNIT_NAME"))

# 사본이 다 있는지 먼저 본다 — REFETCH=False여도 파일이 없으면 아래 셀들이 내려받으러 가므로, 오프라인 재현이면 여기서 멈춘다.
FSC_DAYS = ("20240930", "20241230", "20250331", "20250630", "20250930", "20251230", "20260331", "20260630", "20260930")   # 금융업 시총을 쓰는 분기 마지막 거래일 — 이 목록이 입력 계약이다(v4.8: 2026-09-30 추가)
COPIED = {  # 노트북 사본: 정본(공유 폴더 Projects/econ-data-final-report/Inputs/ 아래)
    RAW / "krx" / "krx_annual_results_2016_2024.csv": "Inputs/krx/krx_annual_results_2016_2024.csv",
    RAW / "two_mcap" / "two_mcap.csv": "Inputs/two_mcap/two_mcap.csv",
    RAW / "freesis" / "증시자금추이.xlsx": "Inputs/freesis/증시자금추이.xlsx",
    RAW / "freesis" / "신용공여잔고추이.xlsx": "Inputs/freesis/신용공여잔고추이.xlsx",
    RAW / "quotes" / "box_12mf.csv": "Knowledge/research-style/corpus-주식전략/txt 외(원경로는 CSV 열)",
    **{RAW / "fsc" / f: f"Inputs/fsc/{f}" for f in   # v4.7: 금융위원회 주식시세정보(공공데이터포털), 분기말·10/30 하루치
       [f"st_{d}.csv" for d in FSC_DAYS] + ["x_20261030.csv"]},
}
DART_EXTRA = {   # v4.8: 과제③에서 받은 상장폐지 회사분 + 2026-11-17 다시 받은 2026년 3분기 보고서
    "del": RAW / "dart" / "multi_acnt_delisted_raw.csv", "q3": RAW / "dart" / "multi_acnt_2026q3_raw.csv",
    "kind_del": RAW / "kind" / "kind_delisted.csv"}
SUPP_FS = [RAW / "dart" / f for f in ("supp_cfs_quarters.csv", "del_supp_cfs_quarters.csv", "q3_supp_cfs_quarters.csv")]   # 지금 상장사 · 상장폐지 회사 · 2026Q3 재수집(같은 규칙)
REQUIRED = [RAW / "ecos" / f"{n}.csv" for n in ECOS] + [RAW / "kind" / "kind_kospi.html", RAW / "dart" / "multi_acnt_raw.csv",
            RAW / "krx" / "krx_2025결산실적_kif.txt"] + SUPP_FS + list(DART_EXTRA.values()) + list(COPIED)
if PUBLIC:   # 공개 모드: 거래소 쪽 사본 대신 data/derived 저장분(s01~s09)이 있어야 한다
    REQUIRED = [p for p in REQUIRED if p.parent.name not in ("kind", "fsc", "two_mcap") and p.name != "krx_2025결산실적_kif.txt"] + [DER / f"s{i:02d}.pkl" for i in range(1, 10)]
missing = [str(p) for p in REQUIRED if not p.exists()]
if missing and not REFETCH:
    raise SystemExit(f"사본 없음 — 멈춘다: {missing}")
for p, src in COPIED.items():
    if p.exists():
        stamp(p.name, source=src, sha256=hashlib.sha256(p.read_bytes()).hexdigest(), copied=datetime.date.fromtimestamp(p.stat().st_mtime).isoformat())

for name, spec in ECOS.items():
    f = RAW / "ecos" / f"{name}.csv"
    if REFETCH or not f.exists():
        fetch_ecos(get_key("ECOS_API_KEY"), *spec, f)
print("ECOS", len(ECOS), "계열 준비")

# %%
DART = "https://opendart.fss.or.kr/api"
REPORTS = ["11013", "11012", "11014", "11011"]          # 1분기·반기·3분기·사업보고서
KEEP_ACCT = ("당기순이익", "당기순이익(손실)", "영업이익", "영업이익(손실)", "자본총계")

def fetch_kind(out):
    u = "https://kind.krx.co.kr/corpgeneral/corpList.do?method=download&marketType=stockMkt"
    out.write_bytes(http(u)); stamp(out.name, source=u)

def parse_kind(path):
    txt = path.read_bytes().decode("euc-kr", "replace")
    rows = []
    for tr in re.findall(r"<tr>(.*?)</tr>", txt, re.S)[1:]:
        c = [html.unescape(re.sub(r"<[^>]+>|&nbsp;", "", x)).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        if len(c) >= 7:
            rows.append({"name": c[0], "stock_code": c[2].zfill(6), "industry": c[3], "listed_on": c[5], "fye": c[6]})
    return pd.DataFrame(rows)

def fetch_dart(key, firms, y0, y1, out):
    z = zipfile.ZipFile(io.BytesIO(http(f"{DART}/corpCode.xml?crtfc_key={key}", key)))
    codes = {e.findtext("stock_code").strip(): e.findtext("corp_code")
             for e in ET.fromstring(z.read("CORPCODE.xml")).iter("list") if (e.findtext("stock_code") or "").strip()}
    corps = [codes[s] for s in firms if s in codes]
    rows = []
    for y in range(y0, y1 + 1):
        for rep in REPORTS:
            for i in range(0, len(corps), 100):
                q = urllib.parse.urlencode({"crtfc_key": key, "corp_code": ",".join(corps[i:i + 100]),
                                            "bsns_year": y, "reprt_code": rep})
                r = json.loads(http(f"{DART}/fnlttMultiAcnt.json?{q}", key))
                if r.get("status") not in ("000", "013"):
                    raise RuntimeError(f"DART {y} {rep}: {r.get('status')} {r.get('message')}")
                rows += [x for x in r.get("list", []) if x.get("account_nm") in KEEP_ACCT]
                time.sleep(0.1)
    cols = ["bsns_year", "reprt_code", "stock_code", "fs_div", "account_nm", "thstrm_nm", "thstrm_dt",
            "thstrm_amount", "thstrm_add_amount", "rcept_no"]
    pd.DataFrame(rows).reindex(columns=cols).to_csv(out, index=False)
    stamp(out.name, source="OpenDART fnlttMultiAcnt", firms=len(corps), years=f"{y0}-{y1}", rows=len(rows))

KIND_F = RAW / "kind" / "kind_kospi.html"
DART_F = RAW / "dart" / "multi_acnt_raw.csv"
if not PUBLIC:   # 공개 모드에는 KIND 목록이 없다 — 이 목록을 쓰는 칸은 아래에서 저장분을 불러온다
    if REFETCH or not KIND_F.exists():
        fetch_kind(KIND_F)
    kind = parse_kind(KIND_F)
    if REFETCH or not DART_F.exists():
        fetch_dart(get_key("DART_API_KEY"), list(kind.stock_code), 2015, 2026, DART_F)

    print("KIND", len(kind), "사 · DART 원자료", DART_F.stat().st_size // 1024, "KB")
    # v4.8: 상장폐지 회사(KIND 상장폐지현황, 유가증권 2015년~, 과제③에서 수집)를 같은 칸으로 붙인다. 지금 상장사는 delisted_on이 비어 있다
    KD = pd.read_csv(DART_EXTRA["kind_del"], dtype=str)
    kind = pd.concat([kind, KD[["name", "stock_code", "industry", "listed_on", "fye", "delisted_on"]]], ignore_index=True)
    assert kind.stock_code.is_unique
    print("KIND 회사 목록(지금 상장사 + 상장폐지):", len(kind), "사 · 상장폐지", len(KD), "사")

# %% [markdown]
# ## 2. 처리
# ### 2.1 월별 계열 읽기

# %%
def ecos(name):
    d = pd.read_csv(RAW / "ecos" / f"{name}.csv", dtype={"TIME": str})
    if len(d.TIME.iloc[0]) == 8:
        return d.assign(t=pd.to_datetime(d.TIME)).set_index("t").VALUE
    return d.assign(t=pd.PeriodIndex(d.TIME, freq="M")).set_index("t").VALUE

M = pd.DataFrame({n: ecos(n) for n in ECOS if n != "kospi_daily"})
M["kospi_mcap"] /= 1e9                       # 천원 → 조원
M["kospi_tv_daily"] /= 1e9                   # 천원 → 조원(거래대금 일평균)
daily = ecos("kospi_daily")
print(M.loc["2024-12":].iloc[[0, -4, -1], :6].round(2).to_string())
print("일별", daily.index.min().date(), "~", daily.index.max().date(), "· 고점", daily.idxmax().date(), daily.max(), "· 마지막", daily.iloc[-1])

# %% [markdown]
# ### 2.2 DART → 회사별 분기 순이익
# - 회사·연도마다 **선택한 계정(순이익·자본총계) 행에** 사업보고서 연결재무제표(CFS)가 있으면 그 해 4개 보고서를 모두 CFS로, 없으면 별도(OFS)로 통일한다. 2026년은 사업보고서 전이라 그 해 어느 보고서든 CFS 행이 있으면 CFS.
# - DART 보고서의 당기 금액: 1분기·반기·3분기는 그 3개월, 사업보고서는 1년 → **4분기 = 사업보고서 − (1~3분기 합)**. 1~3분기 중 하나라도 없으면 4분기는 결측.
# - 같은 회사·연도·보고서에 순이익 행이 둘 이상이면(손익계산서·포괄손익계산서) **값이 있는 행을 먼저** 남기고, 값이 서로 다른 충돌은 아래에 센다.
# - 주요계정 API(`fnlttMultiAcnt`)는 순이익 계정명이 표준이 아닌 회사의 **연결 분기 순이익을 빠뜨린다**(예: 현대자동차 2023년 1~3분기). 대상 규칙(`supp_targets.py`): 사업보고서에 연결 순이익 행이 있는 12월 결산 회사·연도인데 연결 분기 순이익 값이 없는 1~3분기(2016~). 이것을 전체 재무제표 API(`fnlttSinglAcntAll`, CFS)로 다시 조회해 보충한다(`dart_supp.py` — 계정 우선순위 총순이익 ID → 정확 이름 → 지배+비지배, 이름 유사 후보는 채택하지 않음). 조회 결과 "자료 없음(013)"은 원인(상장 전·연결 시작 전 등)을 구분하지 않고 결측으로 둔다. 건수는 아래 출력.
# - 당기(3개월) 칸이 "-"이고 누적 칸에만 금액이 있는 보고서가 있다(대부분 1분기). 1분기는 누적 값을, 반기·3분기는 누적 차이를 쓴다.
# - 보정(누적 칸·보충)으로 생기거나 바뀐 칸은 전부 `out/t_fix.csv`에 남기고, 보정 전후 이익을 2.4에서 비교한다.

# %%
if not PUBLIC:   # 공개 모드: 거래소 원자료(회사별)가 필요한 칸 — 저장해 둔 결과(s01)를 불러온다
    raw_a = pd.read_csv(DART_F, dtype=str)
    for k_ in ("q3",):   # 다시 받은 파일은 수집 기록(sha)과 같아야 한다
        assert hashlib.sha256(DART_EXTRA[k_].read_bytes()).hexdigest() == manifest[DART_EXTRA[k_].name]["sha256"], f"{DART_EXTRA[k_].name}가 수집 기록과 다르다"
    raw_q3 = pd.read_csv(DART_EXTRA["q3"], dtype=str)
    raw_d = pd.read_csv(DART_EXTRA["del"], dtype=str)
    assert list(raw_d.columns) == list(raw_a.columns) and not set(raw_d.stock_code) & set(raw_a.stock_code)   # 열이 같고 회사가 겹치지 않는다
    old_q3 = (raw_a.bsns_year == "2026") & (raw_a.reprt_code == "11014")
    assert set(raw_q3.bsns_year) == {"2026"} and set(raw_q3.reprt_code) == {"11014"}
    raw0 = pd.concat([raw_a[~old_q3], raw_q3.reindex(columns=raw_a.columns), raw_d], ignore_index=True)
    n_dup = int(raw0.duplicated().sum()); raw0 = raw0.drop_duplicates().reset_index(drop=True)   # 주요계정 API가 순이익을 두 자리(ord)에 같은 값으로 준다(과제③ 확인) — 하나만 남긴다
    print(f"원자료: 지금 상장사 {len(raw_a):,}행(그중 11-02 수집 2026년 3분기 {int(old_q3.sum())}행 → 11-17 재수집 {len(raw_q3):,}행으로 교체) + 상장폐지 회사 {len(raw_d):,}행"
          f" → 완전 중복 {n_dup:,}행 빼고 {len(raw0):,}행 · {raw0.stock_code.nunique()}사")
    def prep(r):
        r = r.copy()
        num = lambda s: pd.to_numeric(s.fillna("").str.replace(",", "", regex=False).replace({"-": "", "": None}), errors="coerce")
        r["amt"], r["add"] = num(r.thstrm_amount), num(r.thstrm_add_amount)
        r["acct"] = r.account_nm.str.replace(r"\(손실\)", "", regex=True)
        return r
    def cum_q1(r):
        # 일부 1분기 보고서는 당기(3개월) 칸이 "-"이고 누적 칸에만 금액이 있다 — 1분기는 누적 = 3개월이므로 누적 값을 쓴다
        r.loc[(r.reprt_code == "11013") & r.amt.isna(), "amt"] = r["add"]
        return r
    # ↑ supp_targets.py는 여기까지 실행해 cum_q1(prep(raw0))로 보충 대상을 만든다

    SP = []
    for f in SUPP_FS:
        assert hashlib.sha256(f.read_bytes()).hexdigest() == manifest[f.name]["sha256"], f"{f.name}가 수집 기록과 다르다"
        SP.append(pd.read_csv(f, dtype=str))
    SP[0] = SP[0][~((SP[0].bsns_year == "2026") & (SP[0].reprt_code == "11014"))]   # 2026년 3분기는 재수집분 보충(q3_)만 쓴다
    supp = pd.concat(SP, ignore_index=True)
    assert not supp.duplicated(["stock_code", "bsns_year", "reprt_code"]).any()
    SUPP_KEYS = set(zip(supp.stock_code, supp.bsns_year, supp.reprt_code))
    print("연결 분기 순이익 보충", len(supp), "행(지금 상장사 · 상장폐지 · 2026Q3 재수집 =", [len(x) for x in SP], ") · 선택 경로", supp.pick_path.value_counts().to_dict())
    raw = cum_q1(prep(pd.concat([raw0, supp.reindex(columns=raw0.columns)], ignore_index=True)))
    raw_nofix = prep(raw0)                                                  # 보정 전(보충·누적 칸 없음) — 비교용

    def pick(r, acct, conflicts=None):
        d = r[r.acct == acct].copy()
        has = d[(d.reprt_code == "11011") & (d.fs_div == "CFS")][["stock_code", "bsns_year"]].drop_duplicates().assign(use="CFS")
        d = d.merge(has, on=["stock_code", "bsns_year"], how="left"); d["use"] = d["use"].fillna("OFS")
        h = set(d.loc[(d.bsns_year == "2026") & (d.fs_div == "CFS"), "stock_code"])
        d.loc[(d.bsns_year == "2026") & d.stock_code.isin(h), "use"] = "CFS"
        d = d[d.fs_div == d.use].assign(_na=lambda x: x.amt.isna()).sort_values("_na", kind="stable")   # 값 있는 행 먼저
        k = ["stock_code", "bsns_year", "reprt_code"]
        if conflicts is not None:
            conflicts[acct] = int((d.dropna(subset=["amt"]).groupby(k).amt.nunique() > 1).sum())
        return d.drop_duplicates(k).drop(columns="_na")

    def quarters(r, fill, acct="당기순이익"):   # v4.8: 영업이익 민감도도 같은 함수로
        ni_ = pick(r, acct, CONFLICT if (fill and acct == "당기순이익") else None)
        w = ni_.pivot_table(index=["stock_code", "bsns_year"], columns="reprt_code", values="amt", aggfunc="first")
        if fill:   # 반기·3분기 당기 칸이 비면 누적 차이로 메운다(반기 = 반기 누적 − 1분기, 3분기 = 3분기 누적 − 반기 누적)
            wa = ni_.pivot_table(index=["stock_code", "bsns_year"], columns="reprt_code", values="add", aggfunc="first").reindex(w.index)
            w["11012"] = w["11012"].fillna(wa.get("11012") - w["11013"])
            w["11014"] = w["11014"].fillna(wa.get("11014") - wa.get("11012"))
        w["Q4"] = w["11011"] - w[["11013", "11012", "11014"]].sum(axis=1, min_count=3)
        w = w.rename(columns={"11013": "Q1", "11012": "Q2", "11014": "Q3"})[["Q1", "Q2", "Q3", "Q4"]]
        qq = w.stack().rename("ni").reset_index(); qq.columns = ["stock_code", "year", "q", "ni"]
        return ni_, w, qq.dropna(subset=["ni"])

    CONFLICT = {}
    ni, w, q = quarters(raw, True)
    _, w0, q0 = quarters(raw_nofix, False)
    eq = pick(raw, "자본총계", CONFLICT)
    print("같은 회사·연도·보고서에 값이 다른 행이 둘 이상(충돌, 값 있는 첫 행 사용):", CONFLICT)

    # v4.8: 그 분기 말 코스피 상장사만 남긴다(KIND 상장일·상장폐지일, 과제③과 같은 규칙). 분기말 시가총액은 그날 상장된 회사만 담으므로 이익도 같은 회사로 맞춘다
    LON = pd.to_datetime(kind.set_index("stock_code").listed_on); DEL = pd.to_datetime(kind.set_index("stock_code").delisted_on)
    def listed(d):
        assert set(d.stock_code) <= set(kind.stock_code)
        qe_ = pd.PeriodIndex.from_fields(year=d.year.astype(int), quarter=d.q.str[1].astype(int), freq="Q").end_time.normalize()
        pre_ = d.stock_code.map(LON).to_numpy() > qe_.to_numpy(); post_ = d.stock_code.map(DEL).to_numpy() <= qe_.to_numpy()
        return d[~(pre_ | post_)].copy(), int(pre_.sum()), int(post_.sum())
    assert LON.notna().all()
    n_l0 = len(q); q, N_PRE, N_POST = listed(q); q0, _, _ = listed(q0)
    print(f"그 분기 말 코스피 상장사만: {n_l0:,} → {len(q):,}행(상장 전 −{N_PRE:,} · 폐지 뒤 −{N_POST:,})")

    # 보정 대조표 — 보정으로 생기거나 바뀐 칸
    w0r = w0.reindex(w.index)
    chg_ = (w.notna() & w0r.isna()) | (w.notna() & w0r.notna() & ~np.isclose(w.fillna(0), w0r.fillna(0)))
    FIX = w.where(chg_).stack().dropna().rename("보정 뒤").reset_index(); FIX.columns = ["stock_code", "year", "q", "보정 뒤"]   # pandas 3의 stack은 NaN을 남긴다
    FIX["보정 전"] = [w0r.loc[(s, y), c] for s, y, c in zip(FIX.stock_code, FIX.year, FIX.q)]
    RC = {"Q1": "11013", "Q2": "11012", "Q3": "11014"}
    FIX["종류"] = ["4분기 생김(1~3분기 보정 뒤)" if c == "Q4" else
                  ("보충(전체 재무제표 API)" if (s, y, RC[c]) in SUPP_KEYS else {"Q1": "1분기 누적 칸", "Q2": "반기 누적 차이", "Q3": "3분기 누적 차이"}[c])
                  for s, y, c in zip(FIX.stock_code, FIX.year, FIX.q)]
    print("회사·분기 행", len(q), "· 회사", q.stock_code.nunique(), "· 연도", q.year.min(), "~", q.year.max())
    print("보정으로 생기거나 바뀐 칸(전체, 필터 전):", FIX["종류"].value_counts().to_dict())
    ckpt_save('s01', ['CONFLICT', 'DART_EXTRA', 'N_POST', 'N_PRE', 'SUPP_FS', 'f', 'manifest'])
else:
    globals().update(ckpt_load('s01'))

# %% [markdown]
# ### 2.3 이상치 거르기(단위 오류)와 결산월
# - **규칙**: 분기 |순이익|이 그 회사·연도 보고서들의 |자본총계| 최솟값의 10배를 넘고 0.5조 원도 넘으면 그 회사·연도를 뺀다. 단위 오류(1,000배)는 같은 보고서의 자본총계도 부풀리므로 최솟값을 쓴다.
# - 걸린 것은 하나씩 원 공시를 보고 판정했다(아래 `KEEP`·주석). HMM 2016은 자본잠식 뒤 실제 손실이라 남긴다.
# - 한국거래소 결산실적처럼 **12월 결산 법인만** 합산한다(KIND 결산월).

# %%
if not PUBLIC:   # 공개 모드: 거래소 원자료(회사별)가 필요한 칸 — 저장해 둔 결과(s02)를 불러온다
    eqy = (eq.assign(a=eq.amt.abs()).groupby(["stock_code", "bsns_year"]).a.min()
             .rename("equity").reset_index().rename(columns={"bsns_year": "year"}))
    q = q.merge(eqy, on=["stock_code", "year"], how="left")
    flag = q[(q.ni.abs() > 10 * q.equity) & (q.ni.abs() > 5e11)]
    KEEP = {("011200", "2016")}   # HMM: 2016년 1분기 자본잠식(자본 약 0.04조) 뒤 실제 손실
    # 코오롱머티리얼(144620, 상장폐지 회사) 2020: 1분기 순이익 −1,811,325,553,000,000원 = 반기 누적 −1,711,719,235원 − 반기 3개월 99,606,318원(−1,811,325,553원)의 10⁶배 → 단위 오류(과제③ 2026-11-08 전체 재무제표 API로 확인)
    screen = flag.assign(ni_조=flag.ni / 1e12, 자본_조=flag.equity / 1e12,
                         처리=["남김(실제 손실)" if (s, y) in KEEP else "제외(단위 오류)" for s, y in zip(flag.stock_code, flag.year)])
    screen = screen.merge(kind[["stock_code", "name"]], on="stock_code", how="left")
    print(screen[["stock_code", "name", "year", "q", "ni_조", "자본_조", "처리"]].round(2).to_string(index=False))
    drop = {(s, y) for s, y in zip(flag.stock_code, flag.year) if (s, y) not in KEEP}
    q = q[[(s, y) not in drop for s, y in zip(q.stock_code, q.year)]]
    non12 = set(kind.loc[kind.fye != "12월", "stock_code"])
    q = q[~q.stock_code.isin(non12)].copy()
    q["period"] = pd.PeriodIndex.from_fields(year=q.year.astype(int), quarter=q.q.str[1].astype(int), freq="Q")
    print("12월 결산이 아닌 회사", len(non12), "곳 제외 · 남은 회사", q.stock_code.nunique())
    ckpt_save('s02', ['screen'])
else:
    globals().update(ckpt_load('s02'))

# %% [markdown]
# ### 2.3b 금융업 제외
# 한국거래소 결산실적은 금융업을 따로 집계한다. 분기 합산도 같은 정의로 맞추려고 금융업 회사를 뺀다(정의는 이 셀 한 곳에만 둔다).

# %%
if not PUBLIC:   # 공개 모드: 거래소 원자료(회사별)가 필요한 칸 — 저장해 둔 결과(s03)를 불러온다
    fin_ind = {"금융 지원 서비스업", "보험업", "신탁업 및 집합투자업", "은행 및 저축기관", "보험 및 연금관련 서비스업", "재 보험업"}
    kind["fin"] = kind.industry.isin(fin_ind) | ((kind.industry == "기타 금융업") &
                                                 kind.name.str.contains("금융|카드|캐피탈|KB|신한지주|증권|보험"))
    fin_codes = set(kind.loc[kind.fin, "stock_code"])
    q_all = q.copy()                                    # 금융 포함(참고용)
    q = q[~q.stock_code.isin(fin_codes)].copy()
    fin_out = q_all[q_all.stock_code.isin(fin_codes)]
    print("금융업으로 뺀 회사", fin_out.stock_code.nunique(), "곳 · 남은 회사", q.stock_code.nunique())
    print("뺀 금융업 분기 이익 합(조):", {str(k): v for k, v in (fin_out.groupby("period").ni.sum() / 1e12).loc["2024Q1":].round(2).items()})
    # 금융 포함 계열에 금융사 이익이 실제로 얼마나 들어 있나 — 해마다 1분기의 금융사 수·이익(과거로 갈수록 적으면 금융 포함 계열도 금융 이익이 빠진 것)
    FINY = fin_out[fin_out.q == "Q1"].groupby("year").agg(금융사_수=("stock_code", "nunique"), 금융사_이익_조=("ni", lambda s: s.sum() / 1e12))
    print("금융사 자료(각 해 1분기):", FINY.round(2).T.to_dict())
    ckpt_save('s03', ['FINY'])
else:
    globals().update(ckpt_load('s03'))

# %% [markdown]
# ### 2.4 코스피 분기 이익 합계와 완결성
# 분기마다 자료가 잡힌 회사 수가 직전 4개 분기 중앙값의 90%에 못 미치면 아직 공시가 덜 된 분기로 보고 비운다(v4.7까지 2026년 3분기가 여기에 걸렸다. v4.8은 11/14 공시 마감 뒤 11-17에 다시 받아 완결). 아래 모든 분기 이익은 **금융업 제외**다.

# %%
if not PUBLIC:   # 공개 모드: 거래소 원자료(회사별)가 필요한 칸 — 저장해 둔 결과(s04)를 불러온다
    def agg(d):
        G = d.groupby("period").agg(ni=("ni", "sum"), n=("ni", "size"))
        G["ni"] /= 1e12
        G["complete"] = ~(G.n < 0.9 * G.n.rolling(4).median().shift(1))
        G.loc[~G.complete, "ni"] = np.nan
        return G

    # v5(SPEC v7 §9-4 (가), 대조표 F2): 분기 집계 직전의 최종 표에 금융 판정 회사가 없어야 한다 — 과거 비교 범위 2016Q1~2023Q4
    _qr = q[(q.period >= pd.Period("2016Q1")) & (q.period <= pd.Period("2023Q4"))]
    FIN_LEAK = sorted(set(_qr.stock_code) & fin_codes)
    print("금융업 검사 (가) 집계 직전 표(2016Q1~2023Q4)의 금융 판정 회사:", len(FIN_LEAK), "· 전 기간:", len(set(q.stock_code) & fin_codes))
    assert not FIN_LEAK, f"금융업 검사 (가) 실패 — 멈추고 보고: {FIN_LEAK[:10]}"
    Q = agg(q)
    Q["two"] = q[q.stock_code.isin(TWO)].groupby("period").ni.sum() / 1e12
    Q.loc[~Q.complete, "two"] = np.nan
    Q["rest"] = Q.ni - Q.two
    Q["ttm"] = Q.ni.rolling(4).sum()
    Q["two_ttm"] = Q.two.rolling(4).sum()
    QA = agg(q_all)
    Q["ni_all"] = QA.ni; Q["ttm_all"] = QA.ni.rolling(4).sum()
    LAST = Q.ni.last_valid_index()
    print("완결 분기:", Q.ni.first_valid_index(), "~", LAST, "· 미완결:", list(Q.index[~Q.complete].astype(str)))
    print("분기 회사 수", int(Q.loc[:LAST, "n"].min()), "~", int(Q.loc[:LAST, "n"].max()))
    print(Q.loc["2024Q1":LAST, ["n", "ni", "two", "ttm", "ttm_all"]].round(1).to_string())

    # 분석 포함 비율 — 시장 전체 회사 수 대비. 분자에서 금융·비12월·단위 오류를 일부러 뺐으므로 생존 편향 지표가 아니다.
    firms = M.kospi_firms[M.index.month % 3 == 0]; firms.index = firms.index.asfreq("Q")
    yr_n = q.groupby("year").stock_code.nunique()
    COV = pd.DataFrame({"분석 포함(금융 제외)": Q.n, "금융 포함": QA.n, "시장 전체(ECOS)": firms,
                        "그해 나온 회사 중 이 분기 결측": pd.Series(yr_n.reindex(Q.index.year.astype(str)).to_numpy(), index=Q.index) - Q.n})
    COV["분석 포함 비율(%)"] = 100 * COV["분석 포함(금융 제외)"] / COV["시장 전체(ECOS)"]
    print(COV.loc[[p for p in (pd.Period("2016Q1"), pd.Period("2024Q4"), LAST) if p in COV.index]].round(1).to_string())

    # 보정 전후 — 같은 필터(단위 오류·12월 결산·금융 제외)를 보정 전 분기 표에도 적용해 비교한다
    def filt(d):
        d = d[[(s, y) not in drop for s, y in zip(d.stock_code, d.year)]]
        d = d[~d.stock_code.isin(non12) & ~d.stock_code.isin(fin_codes)].copy()
        d["period"] = pd.PeriodIndex.from_fields(year=d.year.astype(int), quarter=d.q.str[1].astype(int), freq="Q")
        return d
    Q0 = agg(filt(q0)); Q0["ttm"] = Q0.ni.rolling(4).sum()
    FIX = FIX[FIX.stock_code.isin(set(q.stock_code))]
    FIX = FIX[[(s, y) not in drop for s, y in zip(FIX.stock_code, FIX.year)]].reset_index(drop=True)
    print("분석 대상 회사의 보정 칸:", FIX["종류"].value_counts().to_dict(), "· 보정 합(조, 보정 뒤 − 보정 전, 전체 기간):",
          round(float((FIX["보정 뒤"] - FIX["보정 전"].fillna(0)).sum() / 1e12), 2))
    FIXQ = pd.DataFrame({"TTM 보정 전(조)": Q0.ttm, "TTM 보정 뒤(조)": Q.ttm, "회사 수 보정 전": Q0.n, "회사 수 보정 뒤": Q.n}).loc[[pd.Period("2024Q4"), LAST]]
    print(FIXQ.round(2).to_string())
    ckpt_save('s04', ['COV', 'FIX', 'FIXQ', 'M', 'Q0', 'q_all'])
else:
    globals().update(ckpt_load('s04'))

# %% [markdown]
# ### 2.5 바깥 검증 — 한국거래소 결산실적과 맞나
# 한국거래소 보도자료(2026.4.3)의 비금융 연결 순이익과 같은 정의로 맞춰 본다(12월 결산 법인, 금융업·감사의견 비적정·신규 설립·분할합병 제외 626사). 두 가지로 본다: ① 사업보고서 연간 값(연결만), ② **실제 분석에 쓰는 분기 합**(1~4분기, 금융 제외).
# - **품질 관문**: ② 차이가 ±0.5% 안이어야 통과. 넘으면 필터를 맞춰 고치지 않고 멈춰서 보고한다.
# - **승인된 예외(2026-11-03)**: 이 관문은 11-03 실행에서 넘었다(2024 +0.79%, 2025 −0.76%). 원인 조사 뒤 학생(사용자)이 조사를 종결하고 이 결과로 진행하기로 했다("1번은 그만 파도 될거같네"). 그래서 ±1.0% 안이면 예외로 진행하되 결과물에 "관문 미통과 — 승인 예외"를 표시하고, 그 밖이면 다시 멈춘다.

# %%
if not PUBLIC:   # 공개 모드: 거래소 원자료(회사별)가 필요한 칸 — 저장해 둔 결과(s05)를 불러온다
    krx_txt = (RAW / "krx" / "krx_2025결산실적_kif.txt").read_text()
    KRX = {"비금융 순이익 2024": 1417922, "비금융 순이익 2025": 1893910,       # 억원, 보도자료 6쪽 표
           "비금융 지배 순이익 2024": 1280271, "비금융 지배 순이익 2025": 1729372}
    for v in KRX.values():
        assert f"{v:,}" in krx_txt, v                                       # 하드코딩한 정수가 원문 텍스트에 그대로 있는지 검사
    fy = ni[(ni.reprt_code == "11011") & (ni.fs_div == "CFS")].merge(kind[["stock_code", "fin", "fye"]], on="stock_code")
    fy = fy[~fy.fin & (fy.fye == "12월") & np.array([(s, y) not in drop for s, y in zip(fy.stock_code, fy.bsns_year)])]
    qy = q.groupby("year").agg(ni=("ni", "sum"), n=("stock_code", "nunique"))
    q0y = filt(q0).groupby("year").ni.sum()
    check = []
    for y in ("2024", "2025"):
        krx = KRX[f"비금융 순이익 {y}"] / 1e4
        for how, ours, n in (("① 연간 CFS", fy[fy.bsns_year == y].amt.sum() / 1e12, int((fy.bsns_year == y).sum())),
                             ("② 분기 합(분석 계열)", qy.loc[y, "ni"] / 1e12, int(qy.loc[y, "n"])),
                             ("참고: ② 보정 전", q0y.loc[y] / 1e12, int(filt(q0).query("year == @y").stock_code.nunique()))):
            check.append({"연도": y, "방식": how, "우리 합(조)": ours, "회사 수": n, "한국거래소(조)": krx, "차이(%)": 100 * (ours / krx - 1)})
    check = pd.DataFrame(check); print(check.round(2).to_string(index=False))
    KRX_EXCEPTION = {"승인": "2026-11-03 학생 '1번은 그만 파도 될거같네'(원인 조사 종결)", "허용(%)": 1.0}
    gap = check.loc[check["방식"].str.startswith("②"), "차이(%)"].abs()          # 반올림 전 원값으로 판정
    KRX_OK = bool((gap <= 0.5).all())
    if not KRX_OK and not (gap <= KRX_EXCEPTION["허용(%)"]).all():
        raise SystemExit(f"한국거래소 분기 합 대조가 승인 예외 범위(±{KRX_EXCEPTION['허용(%)']}%)도 넘었다 — 멈추고 보고: {gap.round(2).to_dict()}")
    GATE = ("통과" if KRX_OK else
            "한국거래소 분기 합 대조 ±0.5% 미통과(" + " · ".join(f"{y} {v:+.2f}%" for y, v in
            zip(check.loc[check['방식'].str.startswith('②'), '연도'], check.loc[check['방식'].str.startswith('②'), '차이(%)'])) + ") — 승인 예외 11-03")
    # 분기 합(②)과 연간 연결 합(①)의 차이 분해
    for y in ("2024", "2025"):
        a_ = fy[fy.bsns_year == y].groupby("stock_code").amt.sum() / 1e12
        qq = q[q.year == y]; s_ = qq.groupby("stock_code").ni.sum() / 1e12; n_ = qq.groupby("stock_code").q.nunique()
        part = [c for c in a_.index if c in s_.index and n_[c] < 4]
        full = [c for c in a_.index if c in s_.index and n_[c] == 4]
        print(f"{y} ② − ① = {s_.sum() - a_.sum():+.2f}조 · 원인 분해: 별도재무제표만 있는 회사 {s_[~s_.index.isin(a_.index)].sum():+.2f}"
              f" · 연간만 있는 회사 {-a_[~a_.index.isin(s_.index)].sum():+.2f} · 분기 수 < 4인 회사(결측 원인 미확인) {(s_[part] - a_[part]).sum():+.2f}")
        print(f"     산술 정합(독립 검증 아님 — 4분기 = 연간 − 1~3분기라 0이 필연): 네 분기 다 있는 회사 {(s_[full] - a_[full]).sum():+.3f}")
    print("품질 관문:", GATE)
    CTRL = {y: KRX[f"비금융 지배 순이익 {y}"] / KRX[f"비금융 순이익 {y}"] for y in ("2024", "2025")}
    print("지배기업 소유주 몫 비율(비금융)", {k: round(v, 3) for k, v in CTRL.items()}, "— 2025 값을 모든 연도 PER 환산에 쓴다(다른 연도 원자료 없음, 가정)")
    ckpt_save('s05', ['KRX', 'KRX_EXCEPTION', 'KRX_OK', 'RAW', 'check', 'k', 'q', 'v'])
else:
    globals().update(ckpt_load('s05'))

# %% [markdown]
# ### 2.6 한국거래소 연간 이익 — 세 국면 비교용
# 한국거래소·상장회사협의회 결산실적은 해마다 대상 회사가 바뀐다(533~626사). 각 발표는 **같은 표본으로 전년 대비 증감률**을 내므로, 그 증감률을 이어 붙인 **연쇄 지수**를 본값으로 쓰고, 해마다의 발표 수준을 그대로 나눈 값은 표본 변화 영향 확인용으로만 쓴다. CSV 단위는 억원 → 읽자마자 조원으로 바꾼다.

# %%
krx = pd.read_csv(RAW / "krx" / "krx_annual_results_2016_2024.csv").set_index("fiscal_year")
krx["ni_조"] = krx.ni_cur / 1e4; krx["ni_prev_조"] = krx.ni_prev / 1e4
yoy = (krx.ni_yoy_pct / 100).to_dict()
yoy[2025] = KRX["비금융 순이익 2025"] / KRX["비금융 순이익 2024"] - 1          # 2025 보도자료의 같은 표본 2개년
E_chain = {2015: 1.0}
for y in range(2016, 2026):
    E_chain[y] = E_chain[y - 1] * (1 + yoy[y])
E_chain = pd.Series(E_chain)
E_level = krx.ni_조.to_dict(); E_level[2015] = krx.loc[2016, "ni_prev_조"]; E_level[2025] = KRX["비금융 순이익 2025"] / 1e4
E_level = pd.Series(E_level).sort_index()
assert 0.30 < E_level[2025] / E_level[2024] - 1 < 0.35                          # 단위 섞임 방지
dec = M.index.month == 12
mcapY = M.kospi_mcap[dec]; mcapY.index = mcapY.index.year
perY = M.kospi_per[dec]; perY.index = perY.index.year
assert PUBLIC or "총 626사" in krx_txt                                                     # 2025 보도자료: 분석 대상 626사(금융업 등 제외 명시)
n_co = krx.n_companies.to_dict(); n_co[2025] = 626
fin_ex = krx.financials_excluded.to_dict(); fin_ex[2025] = "explicit"
AY = pd.DataFrame({"연쇄 지수(2015=1)": E_chain, "발표 수준(조)": E_level, "같은 표본 전년비(%)": 100 * pd.Series(yoy),
                   "대상 회사 수": pd.Series(n_co), "금융 제외 확인": pd.Series(fin_ex),
                   "연말 시가총액(조)": mcapY, "연말 ECOS PER": perY}).loc[2015:2025]
print(AY.round(3).to_string())

# %% [markdown]
# ## 3. 분석
# ### 3.1 분기 표
# - **이번 국면의 본값(v4.7)은 양쪽 금융업 제외**: `mcap_x = ECOS 시총 − 금융업 시총(금융위원회 종목별 합)`, 이익은 한국거래소와 맞춘 금융 제외 `ttm`, `per_x = mcap_x ÷ ttm` = PER(TTM) — 금융업 판정은 양쪽이 같지만 시가총액은 시장 전체 종목, 이익은 12월 결산·수집 기업이라 기업 표본은 완전히 일치하지 않는다. 이번 노트북에 받은 금융위원회 분기말 사본이 2024Q3부터라 그 앞 분기는 비어 있다(서비스 제공 범위는 포털 안내상 2020년부터 — 이번 감사에서 독립 확인하지 않았다).
# - 비교값: `per_real_all = 시총 ÷ ttm_all`(양쪽 금융 포함 — DART 금융사 자료가 2023Q3부터라 그 앞은 이익이 사실상 금융 제외), `per_real = 시총 ÷ ttm`(범위 혼합, 잔차). 2018~2020 표 1(A)은 2018Q1 금융업 시총 원자료가 없고(2020년 이전) 2020Q1은 받지 않아 `per_real_all`을 그대로 쓴다. 지배 기준 환산 `per_real_ctrl`은 **비금융 2025 지배 비율을 전 연도에 적용한 추정이라 참고값**이다.
# - **1분기 지연 근사**(`ttm_lag1 = ttm.shift(1)`): 현재 수집한 같은 계열을 한 분기 늦춘 것. 그때 실제로 공시돼 있던 값·회사 집합의 복원이 아니다(접수일·정정 전 버전·그때 상장사 목록을 쓰지 않음).
# - 주요 국면 비교(그림 2)는 2024~2026에만 쓴다. v4.8부터 상장폐지 회사(KIND 상장폐지현황 2015년~, 133사)를 붙이고 **그 분기 말 코스피 상장사만** 더한다(과제③과 같은 규칙). 그래도 2023Q3 전 금융사 자료 공백과 비12월 결산 제외가 남으므로 표 1의 2018~2020 DART 값은 **보조 사례**다.

# %%
if not PUBLIC:   # 공개 모드: 거래소 원자료(회사별)가 필요한 칸 — 저장해 둔 결과(s06)를 불러온다
    qe = M.kospi_mcap[M.index.month % 3 == 0]; qe.index = qe.index.asfreq("Q")
    pe = M.kospi_per[M.index.month % 3 == 0]; pe.index = pe.index.asfreq("Q")
    T = Q.join(qe.rename("mcap")).join(pe.rename("per_ecos"))
    T["ttm_lag1"] = T.ttm.shift(1); T["ttm_all_lag1"] = T.ttm_all.shift(1)    # 현재 자료로 만든 1분기 지연 근사
    T["per_real"] = T.mcap / T.ttm                                             # 금융 포함 시총 ÷ 금융 제외 이익(범위 혼합 — 수준 비교에 쓰지 않음)
    T["per_real_all"] = T.mcap / T.ttm_all                                     # 비교: 양쪽 금융 포함 수집분(표 1(A) 2018~2020은 이 값)
    T["per_real_ctrl"] = T.mcap / (T.ttm_all * CTRL["2025"])                   # 참고: 지배 환산(비금융 2025 지배 비율 적용 추정)
    T["per_lag1_ctrl"] = T.mcap / (T.ttm_all_lag1 * CTRL["2025"])              # 상자 (d) 확인 전용: 1분기 지연 근사 · 지배 환산(참고)

    # v4.7: 금융업 시가총액 — 분기 마지막 거래일 코스피 종목별 시가총액(금융위원회)에서 2.3b와 같은 KIND 금융 판정 회사를 더한다.
    # 우선주는 종목코드 앞 5자리로 보통주 회사에 붙인다(예: 000810 삼성화재 → 000815 삼성화재우).
    fin5 = {c[:5] for c in fin_codes}
    def fsc_day(path, day):   # v4.7a: 파일 하나 = 거래일 하나 = KOSPI 종목코드 유일. 어긋나면 멈춘다
        s = pd.read_csv(path, dtype=str)
        assert set(s.basDt) == {day}, f"{path.name}: 날짜 {sorted(set(s.basDt))} ≠ {day}"
        s = s[s.mrktCtg == "KOSPI"].copy()
        assert s.srtnCd.is_unique, f"{path.name}: KOSPI 종목코드 중복"
        s["amt"] = s.mrktTotAmt.astype(float) / 1e12; s["fin"] = s.srtnCd.str[:5].isin(fin5)
        return s
    def fsc_unmatched(s, day):   # 그날 이미 상장한 KIND 금융 판정 회사 중 시세가 없는 곳(상장 전이면 누락이 아니다)
        d = pd.Timestamp(day); lst = pd.to_datetime(kind.listed_on, errors="coerce"); dls = pd.to_datetime(kind.delisted_on, errors="coerce")
        return sorted(kind.loc[kind.fin & (lst <= d) & ~(dls <= d) & ~kind.stock_code.isin(s.srtnCd), "name"])   # v4.8: 그날 이미 폐지된 회사는 누락이 아니다
    n12x5 = {c[:5] for c in non12 - fin_codes}
    FSC, FSC_CHECK = {}, {}
    for d in FSC_DAYS:
        s = fsc_day(RAW / "fsc" / f"st_{d}.csv", d); qk = pd.Period(pd.to_datetime(d), "Q")
        assert qk not in FSC, f"{qk} 분기 파일이 둘이다"
        FSC[qk] = {"거래일": d, "종목 합(조)": s.amt.sum(), "금융업 시총(조)": s.amt[s.fin].sum(), "금융업 종목 수": int(s.fin.sum()),
                  "비12월 결산 비금융 시총(조)": s.amt[s.srtnCd.str[:5].isin(n12x5) & ~s.fin].sum()}   # 시총에는 남고 이익에서는 빠진 쪽
        FSC_CHECK[d] = {"앞 5자리로 붙인 종목": s.loc[s.fin & ~s.srtnCd.isin(fin_codes), "itmsNm"].tolist(), "상장 뒤인데 시세 없는 금융사": fsc_unmatched(s, d)}
    FSC = pd.DataFrame(FSC).T
    T["fin_mcap"] = FSC["금융업 시총(조)"].astype(float)
    T["mcap_x"] = T.mcap - T.fin_mcap                                          # 이번 국면 본값의 시가총액(금융업 제외)
    T["per_x"] = T.mcap_x / T.ttm                                              # 이번 국면 본값의 PER(TTM): 양쪽 금융업 제외(기업 표본은 완전 일치 아님 — 3.1 설명)
    FSC["ECOS 시총(조)"] = T.mcap
    FSC["종목 합 − ECOS(%)"] = 100 * (FSC["종목 합(조)"].astype(float) / FSC["ECOS 시총(조)"] - 1)
    print("금융업 시가총액(금융위원회 종목별 합)과 ECOS 대조:"); print(FSC.round(2).to_string())
    assert FSC["종목 합 − ECOS(%)"].abs().max() < 1, "종목별 합이 ECOS 시총과 1% 넘게 다르다 — 날짜·시장 구분 확인"
    for d, c in FSC_CHECK.items():
        print(f"{d}: 앞 5자리로 붙인 종목 {len(c['앞 5자리로 붙인 종목'])}개 · 상장 뒤인데 시세 없는 금융사 {c['상장 뒤인데 시세 없는 금융사'] or '없음'}")
    print("앞 5자리로 붙인 종목(마지막 분기말):", FSC_CHECK[FSC_DAYS[-1]]["앞 5자리로 붙인 종목"])
    print(T.loc["2024Q3":LAST, ["mcap", "fin_mcap", "mcap_x", "ttm", "ttm_all", "per_x", "per_real_all", "per_real_ctrl", "per_ecos"]].round(2).to_string())
    print("과거 보조 사례 범위 확인:", T.loc[["2018Q1", "2020Q1"], ["per_real_all", "per_real_ctrl", "per_ecos"]].round(1).to_dict("index"))
    ckpt_save('s06', ['CTRL', 'LAST', 'M', 'T'])
else:
    globals().update(ckpt_load('s06'))

# %% [markdown]
# ### 3.1b ECOS 암묵적 이익과 후보 계열의 탐색적 대조
# ECOS 시가총액 ÷ ECOS PER = ECOS PER에 들어 있는 **암묵적 이익**(조). ECOS PER의 공식 산식 각주(표 출처 한국거래소)는 원문으로 확인하지 못했다(API에 각주 없음). 참고로 한국거래소 KIND의 종목 투자지표 안내는 "직전 4개 분기 지배지분 순이익, 반영은 사업보고서 5월·1분기 6월·반기 9월·3분기 12월"이다 — 시장 PER도 같은 방식인지는 각주 원문으로 확인하지 못했다. 적자 기업은 **손실을 이익 합에 넣는 쪽과 숫자로 맞는다**(2025Q2~2026Q2: 적자 포함 합 × 지배 비율 오차 −1.2~+0.2%, 흑자 회사만이면 +5.9~+10.1%, 적자 손실 합 17~23조 — `dbg/cheap_checks.py`). 그래서 아래는 탐색이다 — 암묵적 이익이 실적 공시 달에만 계단처럼 움직이면 "공시된 실적을 쓴다"는 **가설**과 맞고, 매달 움직이면 다른 요인(예측치·구성 변화·정정·반올림)이 섞였을 수 있다. 후보 계열(금융 포함 수집분 × 2025 지배 비율)을 0·1·2분기 늦춰 오차를 분기말 달별로 비교한다.

# %%
Em = M.kospi_mcap / M.kospi_per
chm = Em.pct_change().abs().loc["2016-01":"2026-09"]
print("ECOS 암묵적 이익 전월비 |변화| 평균(%), 달별:", (100 * chm.groupby(chm.index.month).mean()).round(1).to_dict())
Eq = Em[Em.index.month % 3 == 0]; Eq.index = Eq.index.asfreq("Q")
ECOSCHK = pd.DataFrame({"ECOS 암묵적 이익": Eq, **{f"후보 {k}분기 지연": T.ttm_all.shift(k) * CTRL["2025"] for k in (0, 1, 2)},
                        "참고: 금융 제외 1분기 지연": T.ttm.shift(1) * CTRL["2025"]}).loc["2023Q1":LAST]
for c in ECOSCHK.columns[1:]:
    ECOSCHK[c + " 오차(%)"] = 100 * (ECOSCHK[c] / ECOSCHK["ECOS 암묵적 이익"] - 1)
print(ECOSCHK.round(1).to_string())
# 금융 포함 수집분에 금융사가 들어온 첫해부터, 2분기 지연 TTM까지 그 안에 들어오는 분기만 쓴다(그 전 행의 오차는 금융 자료 공백 탓이 섞임)
FIN_Y0 = int(FINY.index[FINY["금융사_수"] >= 10][0]); LAG_FROM = pd.Period(f"{FIN_Y0}Q1") + 3 + 2
err = ECOSCHK.loc[LAG_FROM:, [f"후보 {k}분기 지연 오차(%)" for k in (0, 1, 2)]].abs()
LAGTAB = err.groupby(err.index.quarter * 3).agg(["mean", "count"]).round(1)
LAGTAB.index = [f"{m}월 말" for m in LAGTAB.index]
print(f"분기말 달별 평균 |오차|(%)와 표본 수({LAG_FROM}~{LAST}, 금융사 자료가 있는 구간 — 표본이 작아 탐색용):"); print(LAGTAB.to_string())

# %% [markdown]
# ### 3.1c 시장 PER은 적자 회사를 이익 합에 넣나 (v4.6)
# KIND 반영 일정(3월 말 = 사업보고서 전이라 2분기 지연, 6·9·12월 말 = 1분기 지연)대로 늦춘 회사별 최근 4분기 이익(금융 포함 수집분)을 (가) 적자 회사까지 모두 더한 것과 (나) 흑자 회사만 더한 것으로 나눠, 지배 비율(비금융 2025, 가정)을 곱해 ECOS 암묵적 이익과 맞춰 본다. 금융사 자료가 있는 2024Q4 이후만.

# %%
_f = q_all.sort_values(["stock_code", "period"]).copy()
_f["ttm"] = _f.groupby("stock_code").ni.transform(lambda s: s.rolling(4).sum())
_all = _f.groupby("period").ttm.sum() / 1e12; _pos = _f[_f.ttm > 0].groupby("period").ttm.sum() / 1e12
_rows = []
for p in pd.period_range("2024Q4", LAST, freq="Q"):
    k = 2 if p.quarter == 1 else 1
    _rows.append({"분기말": str(p), "지연(분기)": k, "ECOS 암묵적 이익": Eq[p],
                  "적자 포함 합 오차(%)": 100 * (_all[p - k] * CTRL["2025"] / Eq[p] - 1),
                  "흑자만 합 오차(%)": 100 * (_pos[p - k] * CTRL["2025"] / Eq[p] - 1)})
DEFI = pd.DataFrame(_rows).set_index("분기말")
DEFI_MED = DEFI[["적자 포함 합 오차(%)", "흑자만 합 오차(%)"]].abs().median()
print(DEFI.round(2).to_string()); print("중앙 |오차|(%):", DEFI_MED.round(2).to_dict())

# %% [markdown]
# ### 3.2 나누는 함수
# Δln 시가총액 = Δln 이익 + Δln PER. 이익 몫 = Δln 이익 ÷ Δln 시가총액. 연쇄 지수를 쓴 경우 PER 성분은 "연쇄 이익 대비 배수 변화(잔차)"이지 같은 기업 집합의 관측 PER 변화가 아니다.

# %%
def decomp(m0, m1, e0, e1):
    dm, de = np.log(m1 / m0), np.log(e1 / e0)
    return {"Δln 시총": dm, "Δln 이익": de, "Δln PER": dm - de, "이익 몫(%)": 100 * de / dm, "PER 몫(%)": 100 * (1 - de / dm),
            "판정": "이익 증가가 우세" if de > dm - de else "PER 변화가 우세"}

def summarize(df, keys, main, judged=lambda k: "ECOS" not in str(k)):
    out = []
    for k, g in df.groupby(keys, sort=False):
        m = g[g[main]].iloc[0]
        row = dict(zip(keys, k if isinstance(k, tuple) else (k,)))
        for c in ("Δln 이익", "Δln PER", "이익 몫(%)", "PER 몫(%)"):
            row[c] = m[c]; row[c + " 최소"] = g[c].min(); row[c + " 최대"] = g[c].max()
        row["단정"] = "" if not judged(k) else (g["판정"].iloc[0] if g["판정"].nunique() == 1 else "시작점에 따라 다르다")
        row["시작점 수"] = len(g)
        out.append(row)
    return pd.DataFrame(out)

# %% [markdown]
# ### 3.3 그림 1 표 — 세 국면, 연간
# 이익 기준 셋: ① 실현(한국거래소 연쇄) = 본 막대, ② 실현(한국거래소 발표 수준) = 표본 변화 영향 확인용(그림 밖), ③ 그때 공시(ECOS PER 역산) = 참고 막대(판정 없음). 시작점은 1년 앞뒤로 옮긴다(1년짜리 국면 1·3은 끝과 겹치므로 −1년만).

# %%
BASES = ("실현(KRX 연쇄)", "실현(KRX 수준)", "그때 공시(ECOS)")
rows = []
for ph, (s0, e) in PHASES_A.items():
    for s in STARTS_A[ph]:
        for b in BASES:
            e0, e1 = {"실현(KRX 연쇄)": (E_chain[s], E_chain[e]), "실현(KRX 수준)": (E_level[s], E_level[e]),
                      "그때 공시(ECOS)": (mcapY[s] / perY[s], mcapY[e] / perY[e])}[b]
            d = decomp(mcapY[s], mcapY[e], e0, e1)
            if b.startswith("그때"):
                d["판정"] = ""
            rows.append({"국면": ph, "이익 기준": b, "시작": s, "끝": e, "본 시작점": s == s0, **d})
A = pd.DataFrame(rows)
FIG1 = summarize(A, ["국면", "이익 기준"], "본 시작점")
print(A.round(3).to_string(index=False))
print(FIG1[["국면", "이익 기준", "이익 몫(%)", "이익 몫(%) 최소", "이익 몫(%) 최대", "단정", "시작점 수"]].round(1).to_string(index=False))

# %% [markdown]
# ### 3.4 그림 2 표 — 이번 국면, 분기 누적 경로
# 시작 분기를 0으로 두고 매 분기 누적 Δln 시가총액·Δln 이익(실현)·Δln PER(TTM)을 잰다 — 본값은 시가총액·이익 모두 금융업 제외(v4.7). 시작은 2024Q4(본), 2024Q3·2025Q1(시작 점검).
# 끝점 표의 기준 다섯 — **판정은 ①에만**: ① 실현(양쪽 금융업 제외) 본값 ② 실현(양쪽 금융 포함 수집분) 금융 범위 비교 — DART 금융사 자료 공백으로 시작 2024Q3은 뺀다 ③ 잔차(시총 금융 포함 ÷ 이익 금융 제외, v4.6까지의 비교값) ④ 1분기 지연 근사(양쪽 금융업 제외, 현재 자료를 한 분기 늦춘 것) 이익 시점 민감도 ⑤ 그때 공시(ECOS) 참고.
# ④와 ①의 차이는 "실현 이익과 1분기 지연 이익의 누적 변화 차이"로, 식에 가격이 들어가지 않는다(ln(E_t/E_t−1) − ln(E_s/E_s−1)). 가격이 이익을 먼저 반영한 몫으로 읽지 않는다.

# %%
rows = []
for s in STARTS_Q:
    for t in T.loc[s:LAST].index:
        dm = np.log(T.loc[t, "mcap_x"] / T.loc[s, "mcap_x"]); de = np.log(T.loc[t, "ttm"] / T.loc[s, "ttm"])
        rows.append({"시작": s, "분기": str(t), "Δln 시총": dm, "Δln 이익": de, "Δln PER": dm - de,   # 본값: 양쪽 금융업 제외
                     "Δln 이익(1분기 지연 근사)": np.log(T.loc[t, "ttm_lag1"] / T.loc[s, "ttm_lag1"]),
                     "Δln 시총(금융 포함)": np.log(T.loc[t, "mcap"] / T.loc[s, "mcap"]),
                     "Δln 이익(금융 포함)": np.log(T.loc[t, "ttm_all"] / T.loc[s, "ttm_all"]),
                     "Δln PER(ECOS)": np.log(T.loc[t, "per_ecos"] / T.loc[s, "per_ecos"])})
P = pd.DataFrame(rows)
MAIN_Q = "실현(양쪽 금융업 제외)"
BASES_Q = {MAIN_Q: ("mcap_x", "ttm"), "실현(양쪽 금융 포함 수집분)": ("mcap", "ttm_all"),   # 기준: (시가총액 열, 이익 열)
           "잔차(시총 금융 포함 ÷ 이익 금융 제외)": ("mcap", "ttm"), "1분기 지연 근사(양쪽 금융업 제외)": ("mcap_x", "ttm_lag1"),
           "그때 공시(ECOS)": ("mcap", None)}
endq = []
for s in STARTS_Q:
    for b, (mc, col) in BASES_Q.items():
        if col == "ttm_all" and pd.Period(s) - 3 < pd.Period(f"{FIN_Y0}Q1"):   # 시작 TTM에 금융사 자료가 없는 분기가 들어가면 비교가 안 된다
            continue
        e0, e1 = ((T.loc[s, col], T.loc[END, col]) if col else
                  (T.loc[s, "mcap"] / T.loc[s, "per_ecos"], T.loc[END, "mcap"] / T.loc[END, "per_ecos"]))
        d = decomp(T.loc[s, mc], T.loc[END, mc], e0, e1)
        if b != MAIN_Q:
            d["판정"] = ""
        endq.append({"이익 기준": b, "시작": s, "끝": str(END), "본 시작점": s == PHASE_Q[0], **d})
PQ = pd.DataFrame(endq)
FIG2 = summarize(PQ, ["이익 기준"], "본 시작점", judged=lambda k: (k[0] if isinstance(k, tuple) else k) == MAIN_Q)   # v4.7: 묶음 키가 튜플로 와서 v4.6까지 단정 칸이 늘 비어 있었다
print(PQ.round(3).to_string(index=False))
print(FIG2[["이익 기준", "이익 몫(%)", "이익 몫(%) 최소", "이익 몫(%) 최대", "PER 몫(%)", "단정", "시작점 수"]].round(1).to_string(index=False))
f2 = FIG2.set_index("이익 기준")
_pa = P[P["분기"] == str(END)].set_index("시작")
_pe = P[P["시작"] == PHASE_Q[0]].set_index("분기")
XMAIN = {"이익 기여도(%) 시작 " + s: r(100 * _pa.loc[s, "Δln 이익"] / _pa.loc[s, "Δln 시총"], 1) for s in STARTS_Q}
XMAIN["종료 시점별 이익 기여도(%) 시작 " + PHASE_Q[0]] = {k: r(100 * v["Δln 이익"] / v["Δln 시총"], 1) for k, v in _pe.iterrows() if abs(v["Δln 시총"]) > 0.1}
XMAIN["PER(TTM) 누적 로그 변화"] = {k: r(v["Δln PER"], 3) for k, v in _pe.iterrows()}
XMAIN["PER(TTM) 배"] = {str(p): r(T.loc[p, "per_x"], 1) for p in T.loc[STARTS_Q[0]:LAST].index}
COMP2 = {b: r(f2.loc[b, "이익 몫(%)"], 1) for b in BASES_Q}
print("양쪽 금융업 제외 본값:", XMAIN)
print(f"기준별 이익 몫(%), 시작 {PHASE_Q[0]} → {END}:", COMP2)
# v5.1(골격 v14 네온 감사 F7, 장부 L091): <참고 1>의 금융업 포함 줄 — 끝 2025Q4와 끝 END를 노트북이 직접 낸다(참고, 판정 안 함 — 읽는 규칙을 새로 두지 않는다)
_E25 = pd.Period("2025Q4")
FIN_INCL = {}
for s in STARTS_Q:
    if pd.Period(s) - 3 < pd.Period(f"{FIN_Y0}Q1"):   # 위 BASES_Q와 같은 제외 — 시작 TTM에 금융사 자료가 없는 분기
        FIN_INCL[s] = "자료 없음 — 시작 TTM에 금융사 자료 공백"; continue
    _v = {}
    for t in (_E25, END):
        dm_, de_ = np.log(T.loc[t, "mcap"] / T.loc[s, "mcap"]), np.log(T.loc[t, "ttm_all"] / T.loc[s, "ttm_all"])
        _v[f"이익 기여도(%) 끝 {t}"] = r(100 * de_ / dm_, 1)
    _v["격차(%p)"] = r(_v[f"이익 기여도(%) 끝 {END}"] - _v[f"이익 기여도(%) 끝 {_E25}"], 1)
    FIN_INCL[s] = _v
assert FIN_INCL[PHASE_Q[0]][f"이익 기여도(%) 끝 {END}"] == COMP2["실현(양쪽 금융 포함 수집분)"], "금융업 포함 끝 END 값이 기준표와 다르다 — 멈추고 보고"
print("금융업 포함(양쪽, 참고) 끝 2025Q4·END 이익 기여도:", FIN_INCL)
_px = XMAIN["PER(TTM) 배"]; _pk = max(qs_ := [k for k in _px if k >= PHASE_Q[0]], key=lambda k: _px[k])
FIG2_TITLE = None   # v4.10: XMAIN(3.5) 뒤 그림 칸에서 만든다 — 저점→고점 이익 기여도를 제목에
FIG2_TITLE_PER = (f"PER(TTM)은 {_pk}까지 {_px[PHASE_Q[0]]}배→{_px[_pk]}배로 올랐다가 "
              f"2026년 상반기 이익 급증과 함께 {_px[str(END)]}배로 내려왔다")
print(f"끝 분기 {END} 한 분기 이익 변화(실현 TTM, 로그): {np.log(T.loc[END, 'ttm'] / T.loc[END - 1, 'ttm']):+.3f}")

# 보조: 고정 회사 교집합 — 2023Q4~END 모든 분기에 값이 있는 회사만으로 같은 끝점(처리 기록용, 그림에 안 씀)
win = q[(q.period >= pd.Period("2023Q4")) & (q.period <= END)]
fixed = win.groupby("stock_code").period.nunique().pipe(lambda s: s[s == len(pd.period_range("2023Q4", END, freq="Q"))].index)
tf = win[win.stock_code.isin(fixed)].groupby("period").ni.sum().div(1e12).rolling(4).sum()
s0 = pd.Period(PHASE_Q[0]); dm0 = np.log(T.loc[END, "mcap_x"] / T.loc[s0, "mcap_x"])   # 본값과 같은 시가총액(금융업 제외)
FIXED = {"회사 수": int(len(fixed)), "이익 몫 실현(%)": r(100 * np.log(tf[END] / tf[s0]) / dm0, 1),
         "이익 몫 1분기 지연 근사(%)": r(100 * np.log(tf[END - 1] / tf[s0 - 1]) / dm0, 1)}
print("고정 회사 교집합(보조):", FIXED)
print("보정 전 분기 표로 잰 실현 이익 몫(%):", r(100 * np.log(Q0.ttm[END] / Q0.ttm[s0]) / dm0, 1), "· 보정 뒤:", r(f2.loc[MAIN_Q, "이익 몫(%)"], 1))

# %% [markdown]
# ### 3.5 표 1 — 반론: 이 이익이 사이클 꼭대기라면?
# (A) 직전 반도체 하강기 2018Q1→2020Q1 실제(분기말 상장사 표본의 보조 사례) · (B) 두 회사 쏠림 · (C) 10월 30일 금융업 제외 시가총액(금융위원회 10/30 코스피 종목별 시가총액 합에서 같은 KIND 금융 판정 종목을 뺀 값 — 9월 말 시총 × 종가 비율 근사는 대조용)을 이익 가정별로 나눈 PER. 고점 뒤 기준 이익은 **실측** 2025Q4~2026Q3(v4.8 — v4.7까지는 공시 전이라 2026Q3 = 2026Q2로 가정했다).

# %%
if not PUBLIC:   # 공개 모드: 거래소 원자료(회사별)가 필요한 칸 — 저장해 둔 결과(s07)를 불러온다
    print("※ 품질 관문:", GATE)
    a0, a1 = pd.Period("2018Q1"), pd.Period("2020Q1")
    TA = pd.DataFrame({str(p): {"최근 4분기 이익(조, 금융 제외)": T.loc[p, "ttm"], "최근 4분기 이익(조, 금융 포함 수집분)": T.loc[p, "ttm_all"],
                                "시가총액(조, 금융 포함)": T.loc[p, "mcap"],
                                "PER(시총 ÷ 금융 포함 총순이익)": T.loc[p, "per_real_all"],
                                "참고: PER 지배 환산(비금융 2025 비율 가정)": T.loc[p, "per_real_ctrl"], "ECOS PER": T.loc[p, "per_ecos"]} for p in (a0, a1)})
    TA["변화(%)"] = 100 * (TA[str(a1)] / TA[str(a0)] - 1)
    print(TA.round(1).to_string())
    print(f"주의: DART는 금융사 재무 자료를 2023년 3분기 보고서부터만 준다(API 직접 조회 2026-11-03) — 금융사가 10곳 이상 든 첫 1분기는 {FIN_Y0}년. {a0}·{a1}의 '금융 포함' 이익은 사실상 금융 제외와 같아 PER이 시총(금융 포함) 대비 과대 쪽이다.")
    print("참고(다른 구간의 연간 값 — 검증 아님): 한국거래소 같은 표본 2019 순이익", f"{100 * yoy[2019]:.2f}%",
          "· ECOS 연말 시총 2018→2019", f"{100 * (mcapY[2019] / mcapY[2018] - 1):.1f}%")

    tm = pd.read_csv(RAW / "two_mcap" / "two_mcap.csv")
    tm.index = pd.PeriodIndex(tm.period, freq="Q"); T["two_mcap"] = tm["two_mcap_조"]
    TWO_CHK = {}
    for p_ in FSC.index:   # v4.8: two_mcap.csv에 없는 분기말(2026Q3)은 금융위원회 종목별 시세로 채운다 — 겹치는 분기는 같은 값인지 먼저 본다
        d_ = FSC.loc[p_, "거래일"]; s_ = fsc_day(RAW / "fsc" / f"st_{d_}.csv", d_)
        v_ = s_.amt[s_.srtnCd.str[:5].isin({c[:5] for c in TWO})].sum()   # 삼성전자우 포함
        if pd.notna(T.loc[p_, "two_mcap"]):
            TWO_CHK[str(p_)] = r(100 * (v_ / T.loc[p_, "two_mcap"] - 1), 2)   # 2025Q1만 −0.61%(야후 종가×주식수와 금융위원회 시가총액의 차이, 원인 미확인 — 이 분기는 분해에 안 쓴다)
            assert abs(v_ / T.loc[p_, "two_mcap"] - 1) < 0.01, (p_, v_, T.loc[p_, "two_mcap"])
        else:
            T.loc[p_, "two_mcap"] = v_; print(f"두 회사 시가총액 {p_}: 금융위원회 종목별 합 {v_:,.1f}조로 채움")
    print("두 회사 시가총액: two_mcap.csv 대비 금융위원회 종목별 합 차이(%)", TWO_CHK)
    TB = pd.DataFrame({str(p): {"두 회사 이익 비중(4분기 합, %)": 100 * T.loc[p, "two_ttm"] / T.loc[p, "ttm"],
                                "두 회사 이익 비중(금융업 포함 4분기 합, %)": 100 * T.loc[p, "two_ttm"] / T.loc[p, "ttm_all"],   # v4.5: PER(TTM) 분모 기준
                                "두 회사 시총 비중(%)": 100 * T.loc[p, "two_mcap"] / T.loc[p, "mcap"],
                                "두 회사 시총 비중(금융업 제외 시총, %)": 100 * T.loc[p, "two_mcap"] / T.loc[p, "mcap_x"]} for p in (a0, END, LAST)})   # v4.7: 2018Q1은 금융업 시총 자료 없음
    print(TB.round(1).to_string())

    close = M.kospi_close
    mc_now = M.kospi_mcap.loc["2026-09"] * daily.iloc[-1] / close.loc["2026-09"]
    x1030 = fsc_day(RAW / "fsc" / "x_20261030.csv", "20261030"); FSC_CHECK["20261030"] = {"상장 뒤인데 시세 없는 금융사": fsc_unmatched(x1030, "20261030")}                               # v4.7: 10/30 금융업 시총(금융위원회 종목별 합)
    FIN_NOW = x1030.amt[x1030.fin].sum()
    mc_now_x = x1030.amt.sum() - FIN_NOW                                         # 10/30 실제 종목별 합에서 뺀다(근사 mc_now는 대조용)
    print(f"10/30 종목별 합 {x1030.amt.sum():,.1f}조(근사 {mc_now:,.1f}조와 {100 * (x1030.amt.sum() / mc_now - 1):+.2f}%) · 금융업 {FIN_NOW:,.1f}조 → 금융업 제외 {mc_now_x:,.1f}조")
    assert LAST == END + 1, f"표 1 C는 끝점 다음 분기({END + 1}) 실적이 있어야 한다 — 마지막 완결 분기 {LAST}"
    E0, two0 = T.loc[LAST, "ttm"], T.loc[LAST, "two_ttm"]   # v4.8: 금융업 제외 실측 최근 4분기(2025Q4~2026Q3) — v4.7까지의 'Q3=Q2 가정'을 실측으로 바꿈
    E = {f"고점 뒤 기준: 실측 최근 4분기({LAST - 3}~{LAST})": E0,
         f"참고: 끝점 최근 4분기({END - 3}~{END})": T.loc[END, "ttm"]}
    for x in (0.3, 0.5, 0.6):
        E[f"두 회사 이익 −{x:.0%}"] = E0 - two0 * x
    E["전체 이익 −30%"] = 0.7 * E0
    dd = TA.loc["최근 4분기 이익(조, 금융 제외)", "변화(%)"] / 100   # v4.3: 직전 하강기 폭을 같은 조건(10/30 시총 고정·실측 TTM)에 그대로 — 산술 참고, 예측 아님
    E[f"참고: 전체 이익 −{-dd:.2%}(직전 하강기 폭, 같은 조건)"] = (1 + dd) * E0
    SCN = pd.DataFrame({"이익(조)": E}).assign(PER=lambda d: mc_now_x / d["이익(조)"])   # v4.7: 이익·시총 모두 금융업 제외, PER = 본값
    SCN["참고: PER 지배 환산(가정)"] = SCN.PER / CTRL["2025"]
    print(f"10-30 종가 {daily.iloc[-1]:,.2f} · 시가총액 근사 {mc_now:,.0f}조 · 금융업 제외 {mc_now_x:,.0f}조")
    print(SCN.round(2).to_string())
    # v4.8: 기준 여섯 가지(이익 TTM ~{LAST} / ~{END} × 시총 10/30 / {LAST} 말 / {END} 말) — 이익·시총 시점 선택이 충격을 작게 보이게 하는지 확인. 시총 고정 산술, 예측 아님
    BASES = {f"TTM~{LAST}": (E0, two0), f"TTM~{END}": (T.loc[END, "ttm"], T.loc[END, "two_ttm"])}
    MCS = {"10/30": mc_now_x, f"{LAST} 말": T.loc[LAST, "mcap_x"], f"{END} 말": T.loc[END, "mcap_x"]}
    SCN4 = {f"{bn}·{mn}": {"현재": m / E, **{f"두 회사 −{x:.0%}": m / (E - t * x) for x in (0.3, 0.5, 0.6)},
                            "전체 −30%": m / (0.7 * E), f"전체 −{-dd:.2%}": m / ((1 + dd) * E)}
            for bn, (E, t) in BASES.items() for mn, m in MCS.items()}
    print(pd.DataFrame(SCN4).T.round(1).to_string())
    ckpt_save('s07', ['CTRL', 'FIN_NOW', 'FSC_CHECK', 'GATE', 'LAST', 'M', 'SCN', 'SCN4', 'T', 'TA', 'TB', 'mc_now', 'mcapY'])
else:
    globals().update(ckpt_load('s07'))

# %% [markdown]
# ### 3.6 쏠림 — 두 회사 몫

# %%
CON = T.loc["2024Q1":LAST, ["ni", "two", "rest", "ttm", "two_ttm"]].copy()
CON["두 회사 몫(4분기 합, %)"] = 100 * CON.two_ttm / CON.ttm
print(CON.round(1).to_string())

# v4.4: 주장 ①→② 다리 — 이번 국면(저점→고점) 증가분을 두 회사와 나머지로 나눈다(수준 증가분 기여도)
p0, p1 = pd.Period(PHASE_Q[0], "Q"), pd.Period(PHASE_Q[1], "Q")
BR = {}
for name, tot, two in (("최근 4분기 이익(조, 금융업 제외)", "ttm", "two_ttm"), ("시가총액(조, 금융업 제외)", "mcap_x", "two_mcap"),
                       ("비교: 최근 4분기 이익(조, 금융업 포함)", "ttm_all", "two_ttm"), ("비교: 시가총액(조, 금융업 포함)", "mcap", "two_mcap")):   # v4.7: 본값은 금융업 제외(두 회사는 비금융이라 two_* 그대로)
    d_tot, d_two = T.loc[p1, tot] - T.loc[p0, tot], T.loc[p1, two] - T.loc[p0, two]
    BR[name] = {"시작": T.loc[p0, tot], "끝": T.loc[p1, tot], "증가": d_tot, "두 회사 증가": d_two, "나머지 증가": d_tot - d_two,
                "두 회사 기여도(%)": 100 * d_two / d_tot, "나머지 기여도(%)": 100 * (d_tot - d_two) / d_tot}
BR = pd.DataFrame(BR).T
print(f"{p0}→{p1} 증가분 기여도"); print(BR.round(1).to_string())

# %% [markdown]
# ### 3.6b 민감도 (v4.8, v4.10 보강) — 영업이익 기준 · 지주회사 이중 계산 · 반론 겹쳐 적용
# - **영업이익 기준**: 순이익 대신 영업이익으로 같은 분해를 한다(같은 처리: 연결 우선, 4분기 = 연간 − 1~3분기, 분기말 상장사, 12월 결산, 금융업 제외, 단위 오류 규칙). 순이익에는 지분법·외화·일회성 손익이 섞이므로 본업 이익으로도 결론이 같은지 본다. 본값은 순이익 그대로다.
# - **지주회사 이중 계산**: KIND "기타 금융업" 중 금융 판정에서 빠진 지주회사는 자회사 이익을 연결·지분법으로 다시 담는다. 한국거래소 결산실적도 회사별 연결 순이익을 그대로 더하므로 업계 집계와 같은 정의지만, SK스퀘어(SK하이닉스 지분법)·SK㈜(SK스퀘어 연결)는 하이닉스 이익을 한 번 더 센다. 두 회사를 이익·시가총액에서 함께 뺀 값을 참고로 낸다(본값 아님, 한계 문장 근거).
# - **겹친 몫만 빼기(v4.10)**: 통째로 빼는 대신 하이닉스 이익이 두 번 더 들어간 부분만 뺀다 — 겹친 이익 = 2 × 유효 비율 × 하이닉스 분기 순이익(유효 비율 = SK스퀘어 보고 지분법손익 ÷ 같은 기간 하이닉스 순이익, 보고값은 저장한 공시 원문에 있는지 검사). 겹친 시가총액 = SK스퀘어 시총 + SK㈜ 시총 중 SK스퀘어 지분 몫(SK㈜ 시총까지). 이익만 빼고 시총은 그대로 둔 값도 내서 범위로 읽는다.
# - **반론 겹쳐 적용(v4.10)**: 1분기 지연 근사와 겹친 몫 빼기를 함께 걸어 시작점 셋에서 다시 잰다. 10/30 수준(PER(TTM)·두 회사 비중·두 회사 이익 감소 시 PER)도 겹친 몫을 뺀 값을 낸다.

# %%
if not PUBLIC:   # 공개 모드: 거래소 원자료(회사별)가 필요한 칸 — 저장해 둔 결과(s08)를 불러온다
    _, _, qo = quarters(raw, True, "영업이익")
    qo, _, _ = listed(qo)
    qo = qo.merge(eqy, on=["stock_code", "year"], how="left")
    flag_o = qo[(qo.ni.abs() > 10 * qo.equity) & (qo.ni.abs() > 5e11)]
    drop_o = drop | {(a, b) for a, b in zip(flag_o.stock_code, flag_o.year) if (a, b) not in KEEP}
    print("영업이익 단위 오류 규칙에 걸린 회사·연도(순이익 쪽과 합쳐 뺀다):", sorted({(a, b) for a, b in zip(flag_o.stock_code, flag_o.year)} - drop))
    qo = qo[[(a, b) not in drop_o for a, b in zip(qo.stock_code, qo.year)]]
    qo = qo[~qo.stock_code.isin(non12) & ~qo.stock_code.isin(fin_codes)].copy()
    qo["period"] = pd.PeriodIndex.from_fields(year=qo.year.astype(int), quarter=qo.q.str[1].astype(int), freq="Q")
    QO = agg(qo); QO["ttm"] = QO.ni.rolling(4).sum()
    QO["two_ttm"] = (qo[qo.stock_code.isin(TWO)].groupby("period").ni.sum() / 1e12).rolling(4).sum()
    OI = {}
    for s_ in STARTS_Q:
        for e_ in (END, LAST):
            d_ = decomp(T.loc[s_, "mcap_x"], T.loc[e_, "mcap_x"], QO.loc[s_, "ttm"], QO.loc[e_, "ttm"])
            OI[f"{s_}→{e_}"] = {"영업이익 TTM 시작(조)": QO.loc[s_, "ttm"], "끝(조)": QO.loc[e_, "ttm"], "회사 수 끝": int(QO.loc[e_, "n"]),
                                "이익 몫(%) 영업이익": d_["이익 몫(%)"], "이익 몫(%) 순이익(본값 계열)": 100 * np.log(T.loc[e_, "ttm"] / T.loc[s_, "ttm"]) / d_["Δln 시총"],
                                "두 회사 기여도(%) 영업이익": 100 * (QO.loc[e_, "two_ttm"] - QO.loc[s_, "two_ttm"]) / (QO.loc[e_, "ttm"] - QO.loc[s_, "ttm"])}
    OI = pd.DataFrame(OI).T
    print("영업이익 기준 분해(시가총액은 본값과 같은 금융업 제외):"); print(OI.round(1).to_string())
    print("분기 영업이익·순이익 합(조, 금융업 제외):"); print(pd.DataFrame({"영업이익": QO.ni, "순이익": Q.ni, "영업이익 회사 수": QO.n, "순이익 회사 수": Q.n}).loc["2024Q3":LAST].round(1).to_string())

    HOLD_ALL = set(kind.loc[(kind.industry == "기타 금융업") & ~kind.fin, "stock_code"])   # 금융 판정에서 빠진 '기타 금융업'(대부분 지주회사)
    HOLD = {"402340": "SK스퀘어", "034730": "SK"}                                             # 하이닉스 이익을 다시 담는 두 회사(지분법·연결)
    _h = lambda codes: q[q.stock_code.isin(codes)].groupby("period").ni.sum().reindex(Q.index).fillna(0).rolling(4).sum() / 1e12
    HO = pd.DataFrame({"기타 금융업 비금융 판정 TTM(조)": _h(HOLD_ALL), "SK스퀘어·SK TTM(조)": _h(HOLD), "전체 TTM(조)": Q.ttm}).loc["2024Q3":LAST]
    HO["기타 금융업 몫(%)"] = 100 * HO.iloc[:, 0] / HO["전체 TTM(조)"]; HO["SK스퀘어·SK 몫(%)"] = 100 * HO.iloc[:, 1] / HO["전체 TTM(조)"]
    print(f"'기타 금융업' 중 금융 판정 밖 {len(HOLD_ALL)}사 · 이익 비중:"); print(HO.round(1).to_string())
    hm = {}
    for p in (p0, p1):   # 두 회사 시가총액(우선주 포함) — 금융위원회 분기말 종목별
        d = FSC.loc[p, "거래일"]; s_ = fsc_day(RAW / "fsc" / f"st_{d}.csv", d)
        hm[p] = s_.amt[s_.srtnCd.str[:5].isin({c[:5] for c in HOLD})].sum()
    ex_e0, ex_e1 = T.loc[p0, "ttm"] - HO.loc[p0, "SK스퀘어·SK TTM(조)"], T.loc[p1, "ttm"] - HO.loc[p1, "SK스퀘어·SK TTM(조)"]
    d_h = decomp(T.loc[p0, "mcap_x"] - hm[p0], T.loc[p1, "mcap_x"] - hm[p1], ex_e0, ex_e1)
    HOLDX = {"이익 기여도(%) 본값": XMAIN["이익 기여도(%) 시작 " + PHASE_Q[0]], "이익 기여도(%) 두 지주회사 뺌": r(d_h["이익 몫(%)"], 1),
             "두 회사 이익 기여도(%) 본값": r(BR.loc["최근 4분기 이익(조, 금융업 제외)", "두 회사 기여도(%)"], 1),
             "두 회사 이익 기여도(%) 두 지주회사 뺌": r(100 * (T.loc[p1, "two_ttm"] - T.loc[p0, "two_ttm"]) / (ex_e1 - ex_e0), 1),
             "두 회사 시총 기여도(%) 본값": r(BR.loc["시가총액(조, 금융업 제외)", "두 회사 기여도(%)"], 1),
             "두 회사 시총 기여도(%) 두 지주회사 뺌": r(100 * (T.loc[p1, "two_mcap"] - T.loc[p0, "two_mcap"]) / ((T.loc[p1, "mcap_x"] - hm[p1]) - (T.loc[p0, "mcap_x"] - hm[p0])), 1),
             "두 지주회사 시총(조)": {str(k): r(v, 1) for k, v in hm.items()}}
    print(f"{p0}→{p1} 두 지주회사(SK스퀘어·SK)를 이익·시가총액에서 함께 뺀 참고값:", HOLDX)

    # v4.10: 겹친 몫만 뺀다(2026-11-18 감사 반영). 두 지주회사를 통째로 빼는 대신 SK하이닉스 이익·가치가 두 번 더 들어간 부분만 뺀다.
    # 이익(당기순이익, 비지배 포함): SK스퀘어는 하이닉스 지분만큼 지분법이익으로 담고(1번째 겹침), SK㈜는 SK스퀘어를 연결해 그 지분법이익을 100% 다시 담는다(2번째 겹침).
    #   겹친 이익(분기) = 2 × (그해 유효 비율) × 하이닉스 분기 순이익. 유효 비율 = SK스퀘어가 보고한 하이닉스 지분법손익 ÷ 같은 기간 하이닉스 순이익(우리 자료).
    #   보고값은 SK스퀘어 연결 주석 '관계기업투자 장부금액 변동내역'(2024·2025 사업보고서 연간, 2026 3분기보고서 1~3분기 누적) — 저장한 원문에 숫자가 그대로 있는지 검사한다.
    #   (명목 지분율 20.07%·20.50%는 하이닉스 최대주주 현황의 값이고 SK스퀘어는 지분법에 유효지분율 21.20%(2024말)·20.82%(2025말)·20.55%(2026.9말)를 쓴다고 주석에 적는다 → 보고값으로 맞춘다)
    #   2026년 비율은 1~3분기 누적으로 정한다. 독립 검증은 2025년 1~3분기 누적 보고값(연간 비율로 계산한 값과 비교).
    # 시가총액: SK스퀘어 시가총액 전부 + SK㈜ 시가총액 중 SK스퀘어 지분 몫(그해 말 SK㈜ 지분율, SK스퀘어 최대주주 현황). 단 SK㈜ 시총이 그 지분 시가보다 작으면(지주회사 할인) SK㈜ 시총까지만 뺀다.
    #   (처음 시도한 '지분율 × 하이닉스 시총'이나 상한 없는 'SK스퀘어 시총 × 1.32'는 두 회사 실제 시총을 넘어 버려 쓰지 않는다)
    #   겹친 이익은 두 지주회사 순이익 합보다 클 수 있다(두 회사의 다른 사업이 적자) → '겹친 몫만'과 '통째로'는 포함 관계가 아니다. 그래서 범위로 읽는다.
    HX, HD = "000660", RAW / "dart" / "holdco"
    for f_ in sorted(HD.glob("*")) + sorted((RAW / "ecos" / "meta").glob("ecos_901Y014_주석*")):   # v4.10: 11-18 받은 공시·ECOS 주석을 입력 목록에 등록
        stamp(f"{f_.parent.name}/{f_.name}", source="OpenDART(SK하이닉스·SK스퀘어·SK㈜ 정기보고서·최대주주 현황)" if f_.parent == HD else "ECOS 통계표 901Y014 화면 주석",
              sha256=hashlib.sha256(f_.read_bytes()).hexdigest(), copied=datetime.date.fromtimestamp(f_.stat().st_mtime).isoformat())
    def _doc_text(name):
        with zipfile.ZipFile(HD / name) as z_:
            return "".join(z_.read(n).decode("utf-8", "ignore") for n in z_.namelist())
    _d24, _d25, _d26 = (_doc_text(f"doc_402340_{rn}.zip") for rn in ("20250319001044", "20260317000830", "20261116001068"))
    EQG = {"2023": (-1935642, _d24, "2024 사업보고서 전기"), "2024": (4193866, _d25, "2025 사업보고서 전기"), "2025": (9037459, _d25, "2025 사업보고서 당기"),
           "2026 1~3분기": (35615285, _d26, "2026 3분기보고서 당누적"), "2025 1~3분기": (5859340, _d26, "2026 3분기보고서 전누적")}   # 백만원
    for k_, (v_, t_, _) in EQG.items():
        assert f"{abs(v_):,}" in t_, f"지분법손익 {k_} {v_}이 저장한 원문에 없다"
    hx_ni = q[q.stock_code == HX].groupby("period").ni.sum().reindex(Q.index) / 1e12
    _qs = lambda y, n=4: [pd.Period(f"{y}Q{k}", "Q") for k in range(1, n + 1)]
    RATE = {y: EQG[k_][0] / 1e6 / hx_ni[_qs(y, n)].sum() for y, k_, n in ((2023, "2023", 4), (2024, "2024", 4), (2025, "2025", 4), (2026, "2026 1~3분기", 3))}
    rate_q = pd.Series([RATE.get(p_.year, np.nan) for p_ in Q.index], index=Q.index)
    OV = pd.DataFrame({"하이닉스 분기 순이익(조)": hx_ni, "유효 비율": rate_q, "겹친 이익 분기(조)": 2 * rate_q * hx_ni})
    OV["겹친 이익 TTM(조)"] = OV["겹친 이익 분기(조)"].rolling(4).sum()
    OV_CHECK = {"2025 1~3분기": {"연간 비율로 계산(조)": r(float((rate_q * hx_ni)[_qs(2025, 3)].sum()), 3), "SK스퀘어 보고(조)": EQG["2025 1~3분기"][0] / 1e6}}
    print("유효 비율(보고 지분법손익 ÷ 하이닉스 순이익):", {k: round(v, 4) for k, v in RATE.items()}, "· 독립 검증:", OV_CHECK)
    _sk = {}
    for f_, y_ in (("hyslr_402340_2025_11011.json", None), ("hyslr_402340_2026_11012.json", None)):
        for x_ in json.loads((HD / f_).read_text())["list"]:
            if x_["nm"].startswith("SK㈜") and x_["stock_knd"].startswith("의결권"):
                yy = int(x_["stlm_dt"][:4]); _sk[yy] = float(x_["trmend_posesn_stock_qota_rt"]) / 100; _sk.setdefault(yy - 1, float(x_["bsis_posesn_stock_qota_rt"]) / 100)
    SK_STAKE = dict(sorted(_sk.items()))   # 그해 말(2026은 6월 말) SK㈜의 SK스퀘어 지분율
    print("SK㈜의 SK스퀘어 지분율:", SK_STAKE)
    def ov_mcap(s_, year):
        sq = s_.amt[s_.srtnCd.str[:5] == "40234"].sum(); sk = s_.amt[s_.srtnCd.str[:5] == "03473"].sum()   # 우선주 포함
        return {"SK스퀘어(조)": sq, "SK㈜(조)": sk, "SK㈜ 몫 지분 시가(조)": SK_STAKE[year] * sq, "겹친 시총(조)": sq + min(sk, SK_STAKE[year] * sq)}
    OVM = {}
    for p in T.loc[STARTS_Q[0]:LAST].index:
        d = FSC.loc[p, "거래일"]; OVM[p] = ov_mcap(fsc_day(RAW / "fsc" / f"st_{d}.csv", d), p.year)
    OVM = pd.DataFrame(OVM).T
    ovt, ovt1, ovmc = OV["겹친 이익 TTM(조)"], OV["겹친 이익 TTM(조)"].shift(1), OVM["겹친 시총(조)"]
    # (1) 본 끝점: 겹친 이익·시총 모두 뺌 / 이익만 뺌(시총 그대로) — 범위
    oe0, oe1 = T.loc[p0, "ttm"] - ovt[p0], T.loc[p1, "ttm"] - ovt[p1]
    d_ov = decomp(T.loc[p0, "mcap_x"] - ovmc[p0], T.loc[p1, "mcap_x"] - ovmc[p1], oe0, oe1)
    d_ov_e = decomp(T.loc[p0, "mcap_x"], T.loc[p1, "mcap_x"], oe0, oe1)
    # (2) 시작점 셋 × (겹친 몫만 / 1분기 지연만 / 둘 다) — 반론을 겹쳐 적용(끝 END)
    COMB = {}
    for s0 in STARTS_Q:
        s0 = pd.Period(s0, "Q"); m0, m1 = T.loc[s0, "mcap_x"], T.loc[END, "mcap_x"]; om0, om1 = ovmc[s0], ovmc[END]
        COMB[str(s0)] = {"본값": decomp(m0, m1, T.loc[s0, "ttm"], T.loc[END, "ttm"])["이익 몫(%)"],
                         "겹친 몫만 뺌": decomp(m0 - om0, m1 - om1, T.loc[s0, "ttm"] - ovt[s0], T.loc[END, "ttm"] - ovt[END])["이익 몫(%)"],
                         "1분기 지연만": decomp(m0, m1, T.loc[s0, "ttm_lag1"], T.loc[END, "ttm_lag1"])["이익 몫(%)"],
                         "1분기 지연 + 겹친 몫 뺌": decomp(m0 - om0, m1 - om1, T.loc[s0, "ttm_lag1"] - ovt1[s0], T.loc[END, "ttm_lag1"] - ovt1[END])["이익 몫(%)"]}
    COMB = pd.DataFrame(COMB).T
    print(f"시작점별 이익 기여도(%) — 끝 {END}, 반론 겹쳐 적용:"); print(COMB.round(1).to_string())
    # (3) 10/30 수준(C06): 겹친 몫을 뺀 PER(TTM)·두 회사 비중·두 회사 이익 감소 시 PER — 하이닉스 이익이 줄면 겹친 이익도 같은 비율로 준다
    #     그러면 겹친 몫이 든 전체 이익은 '전체 − 두 회사 × x − 겹친 이익 × x', 남은 겹친 이익 '겹친 이익 × (1 − x)'를 빼면 분모 = 전체 − 겹친 이익 − 두 회사 × x
    #     (v5 고침, SPEC v7 §4: v4.10은 '전체 − 두 회사 × x − 겹친 이익 × (1 − x)'로 줄어든 겹친 이익을 한 번만 반영했다)
    om_now = ov_mcap(x1030, 2026)["겹친 시총(조)"]; ovL = ovt[LAST]
    ov_now = {"겹친 이익 TTM {LAST}(조)".format(LAST=LAST): r(ovL, 2), "겹친 시총 10/30(조)": r(om_now, 1),
              "PER(TTM) 본값": r(mc_now_x / E0, 2), "PER(TTM) 겹친 몫 뺌": r((mc_now_x - om_now) / (E0 - ovL), 2),
              "두 회사 이익 비중(%) 본값": r(100 * two0 / E0, 1), "두 회사 이익 비중(%) 겹친 몫 뺌": r(100 * two0 / (E0 - ovL), 1)}
    for x in (0.3, 0.5, 0.6):
        ov_now[f"두 회사 −{x:.0%} PER 본값"] = r(mc_now_x / (E0 - two0 * x), 2)
        _fx = (mc_now_x - om_now) / (E0 - ovL - two0 * x)
        _id = ((mc_now_x - om_now) / (E0 - ovL)) / (1 - x * two0 / (E0 - ovL))   # 겹친 몫 뺀 PER ÷ (1 − x × 겹친 몫 뺀 두 회사 비중)
        assert abs(_fx / _id - 1) < 1e-9, ("겹친 몫 뺀 PER 항등식 불일치", x, _fx, _id)
        assert abs(_fx - {0.3: 10.50, 0.5: 13.16, 0.6: 15.08}[x]) <= 0.1, ("감사 검산값과 0.1배 넘게 다르다 — 멈추고 보고", x, _fx)
        ov_now[f"두 회사 −{x:.0%} PER 겹친 몫 뺌"] = r(_fx, 2)
    print("10/30 수준, 겹친 몫 뺌:", ov_now)
    OVX = {"유효 비율": {str(k): r(v, 4) for k, v in RATE.items()}, "보고 지분법손익(백만원)": {k: v[0] for k, v in EQG.items()},
           "보고 출처": {k: v[2] for k, v in EQG.items()}, "검증": OV_CHECK, "SK㈜의 SK스퀘어 지분율": {str(k): v for k, v in SK_STAKE.items()},
           "겹친 이익 TTM(조)": {str(p): r(ovt[p], 2) for p in (p0, p1, LAST)},
           "지주회사 시총": {str(p): {k: r(v, 1) for k, v in OVM.loc[p].items()} for p in (p0, p1)},
           "이익 기여도(%) 겹친 몫만 뺌": r(d_ov["이익 몫(%)"], 1), "이익 기여도(%) 이익만 뺌(시총 그대로)": r(d_ov_e["이익 몫(%)"], 1),
           "두 회사 이익 기여도(%) 겹친 몫만 뺌": r(100 * (T.loc[p1, "two_ttm"] - T.loc[p0, "two_ttm"]) / (oe1 - oe0), 1),
           "두 회사 시총 기여도(%) 겹친 몫만 뺌": r(100 * (T.loc[p1, "two_mcap"] - T.loc[p0, "two_mcap"]) / ((T.loc[p1, "mcap_x"] - ovmc[p1]) - (T.loc[p0, "mcap_x"] - ovmc[p0])), 1),
           "이익 증가(조) 본값 → 겹친 몫만 뺌": [r(T.loc[p1, "ttm"] - T.loc[p0, "ttm"], 1), r(oe1 - oe0, 1)],
           "시작점별 반론 겹침": {k: {c: r(v, 1) for c, v in row.items()} for k, row in COMB.iterrows()},
           "10/30 수준": ov_now}
    print(f"{p0}→{p1} 겹친 몫만 뺀 참고값:", {k: v for k, v in OVX.items() if "기여도" in k or "증가" in k})
    # v4.10: 직전 하강기(2018Q1→2020Q1) 두 회사만의 이익 변화 — C05 → C06 다리(이 이익은 크게 출렁인 전례가 있다)
    DOWN2 = {"두 회사 TTM 2018Q1(조)": r(T.loc["2018Q1", "two_ttm"], 1), "두 회사 TTM 2020Q1(조)": r(T.loc["2020Q1", "two_ttm"], 1),
             "두 회사 변화(%)": r(100 * (T.loc["2020Q1", "two_ttm"] / T.loc["2018Q1", "two_ttm"] - 1), 1),
             "전체 변화(%)": r(100 * (T.loc["2020Q1", "ttm"] / T.loc["2018Q1", "ttm"] - 1), 1)}
    print("직전 하강기 두 회사 이익:", DOWN2)
    ckpt_save('s08', slim={'EQG': lambda d: {k: (v[0], None, v[2]) for k, v in d.items()}}, names=['COMB', 'DOWN2', 'EQG', 'FSC', 'HO', 'HOLDX', 'OI', 'OVM', 'OVX', 'RAW', 'XMAIN', 'd_', 'd_ov_e', 'm0', 'm1', 'mc_now_x', 'n', 'ovmc', 'ovt', 'ovt1', 'p0', 'p1', 'v', 'y', 'y_'])
else:
    globals().update(ckpt_load('s08'))

# %% [markdown]
# ### 3.6c 과거 비교 · 겹친 몫 뺀 2025년 말 값 (v5 — SPEC v7 §9 3·4·5·8번, 대조표 2026-11-23 v7 F1~F4)
# - 구간과 읽는 규칙은 SPEC v7 2·4절에 고정돼 있다. 과거 비교의 구간·규칙은 탐색 계산으로 값을 본 뒤에 정했고, 겹친 몫 뺀 2025년 말 값은 값을 내기 전에 정했다(머리글 고지).
# - **과거 첫 한 해 분해**: 연간 표(연말 ECOS 시가총액 — 금융업 포함, 한국거래소 연쇄·발표 수준 이익)에 `decomp()`를 그대로 건다. PER 항은 잔차다. ECOS 줄은 참고로만 찍고 판정하지 않는다.
# - **과거 두 회사 기여도**: 다리 표(`BR`)와 같은 식 — (끝 두 회사 최근 4분기 이익 − 시작) ÷ (끝 전체 − 시작). 먼저 금융업 검사와 고점 규칙 셋을 찍는다.
# - **겹친 몫 뺀 2025년 말 값**: `COMB`와 같은 계산을 (시작, 끝)을 받는 꼴로 써서 끝 2025Q4를 낸다. 끝 2026Q2를 다시 내어 기존 값과 같은지 본다.

# %%
# (1) 과거 첫 한 해 분해 — 줄마다 이름. 기존 국면 정의(PHASES_A·STARTS_A)와 그림 1 표는 건드리지 않는다
FY_ROWS = [("앞선 상승 첫 한 해", 2019, 2020), ("앞선 상승 시작 한 해 앞당김", 2018, 2020), ("앞선 상승 둘째 해", 2020, 2021),
           ("앞선 상승 전체", 2019, 2021), ("이번 상승 시작 한 해 앞당김", 2023, 2025), ("이번 상승 첫 한 해", 2024, 2025)]
FY_BASES = {"실현(KRX 연쇄)": E_chain, "실현(KRX 수준)": E_level}
FY_ECOS = "그때 공시(ECOS) — 참고, 판정 안 함"
def band(v):   # SPEC v7 §4 첫 한 해 2번: 세 띠
    return "읽지 않음" if not np.isfinite(v) else ("0% 미만" if v < 0 else ("0~100%" if v <= 100 else "100% 초과"))
fy = []
for nm, s_, e_ in FY_ROWS:
    for b_, ser in FY_BASES.items():
        fy.append({"줄": nm, "시작": s_, "끝": e_, "이익 기준": b_, **decomp(mcapY[s_], mcapY[e_], ser[s_], ser[e_])})
    fy.append({"줄": nm, "시작": s_, "끝": e_, "이익 기준": FY_ECOS, **decomp(mcapY[s_], mcapY[e_], mcapY[s_] / perY[s_], mcapY[e_] / perY[e_])})
FY = pd.DataFrame(fy).drop(columns="판정")
FY["띠"] = [band(v) if b_ != FY_ECOS else "" for v, b_ in zip(FY["이익 몫(%)"], FY["이익 기준"])]
_ph_of = {(s_, e0_): ph for ph, (s0_, e0_) in PHASES_A.items() for s_ in STARTS_A[ph]}
_n_chk = 0
for _, row in FY[FY["이익 기준"] != FY_ECOS].iterrows():   # 이미 계산돼 있던 줄은 그림 1 표와 끝자리까지 같아야 한다
    k_ = (row["시작"], row["끝"])
    if k_ in _ph_of:
        a_ = A[(A["국면"] == _ph_of[k_]) & (A["이익 기준"] == row["이익 기준"]) & (A["시작"] == k_[0]) & (A["끝"] == k_[1])]
        assert len(a_) == 1 and a_["이익 몫(%)"].iloc[0] == row["이익 몫(%)"], ("첫 한 해 표가 그림 1 표와 다르다", k_, row["이익 기준"])
        f_ = FIG1[(FIG1["국면"] == _ph_of[k_]) & (FIG1["이익 기준"] == row["이익 기준"])].iloc[0]
        assert row["이익 몫(%)"] in (f_["이익 몫(%)"], f_["이익 몫(%) 최소"], f_["이익 몫(%) 최대"]), ("그림 1 본값·최소·최대에 없다", k_)
        _n_chk += 1
assert _n_chk == 8, f"그림 1과 맞춰 본 줄이 {_n_chk}개 — 2020→2021·2019→2021·2023→2025·2024→2025 × 두 기준 = 8이어야 한다"
_fyv = FY.set_index(["줄", "이익 기준"])["이익 몫(%)"]
_same = {b_: band(_fyv[("앞선 상승 첫 한 해", b_)]) == band(_fyv[("이번 상승 첫 한 해", b_)]) for b_ in FY_BASES}
_same_early = {b_: band(_fyv[("앞선 상승 시작 한 해 앞당김", b_)]) == band(_fyv[("이번 상승 시작 한 해 앞당김", b_)]) for b_ in FY_BASES}
FY_VERDICT = {"제 시작 해에서 끊은 첫 한 해가 두 기준 모두 같은 띠": all(_same.values()), "기준별 같은 띠": _same,
              "시작을 한 해 앞당겨도 같은 띠": _same_early,
              "쓰는 말": ("국면의 시작 해에서 한 해를 끊으면 닮았다" + ("" if all(_same_early.values()) else " — 시작을 한 해 앞당기면 닮지 않는다")
                         if all(_same.values()) else "'닮았다'를 쓰지 않는다")}
print(FY.round(3).to_string(index=False)); print("첫 한 해 판정:", FY_VERDICT)
FY_OUT = {"rows": json.loads(FY.round(3).to_json(orient="records", force_ascii=False)), "verdict": FY_VERDICT, "checked_against_fig1": _n_chk}

# %%
if not PUBLIC:   # 공개 모드: 거래소 원자료(회사별)가 필요한 칸 — 저장해 둔 결과(s09)를 불러온다
    # (2) 과거 두 회사 기여도 — 금융업 검사(2016Q1~2023Q4, 대조표 F2) → 고점 규칙 셋 → 구간 전부 → 판정
    R0, R1 = pd.Period("2016Q1", "Q"), pd.Period("2023Q4", "Q")
    _inr = lambda d: d[(d.period >= R0) & (d.period <= R1)]
    _qs_r = pd.period_range(R0, R1, freq="Q")
    _fo = _inr(fin_out)
    FIN_B = pd.DataFrame({"금융 판정 회사 수": _fo.groupby("period").stock_code.nunique(),
                          "금융 판정 회사 이익(조)": _fo.groupby("period").ni.sum() / 1e12}).reindex(_qs_r).fillna(0)          # (나) 빼진 것
    _blank = kind.groupby("stock_code").industry.apply(lambda s_: s_.fillna("").astype(str).str.strip().eq("").all())
    _qr2 = _inr(q).assign(blank=lambda d: d.stock_code.map(_blank).fillna(True).astype(bool))                                    # KIND 표에 없는 회사도 빈칸으로 센다
    # 장부 L080(2026-11-23 사용자 결정, 결과를 본 뒤): 업종 칸이 빈 2017년 상장폐지 선박투자회사 8곳은 그대로 두고 한계에 적는다 — 이 8곳 밖이 나오면 그대로 멈춘다
    BLANK_OK = {"083350": "동북아10호선박투자", "083360": "동북아11호선박투자", "083390": "동북아14호선박투자", "090970": "코리아01호",
                "090980": "코리아02호", "090990": "코리아03호", "091000": "코리아04호", "139200": "하이골드2호"}
    _bk = _qr2[_qr2.blank]
    FIN_C = _bk[~_bk.stock_code.isin(BLANK_OK)].groupby("period").stock_code.nunique().reindex(_qs_r).fillna(0).astype(int)        # (다) 예외 밖
    _bk_ttm = (_bk[_bk.stock_code.isin(BLANK_OK)].groupby("period").ni.sum() / 1e12).reindex(Q.index).fillna(0).rolling(4).sum()
    FIN_C_OK = {"회사": BLANK_OK, "분기별 회사 수": {str(k): int(v) for k, v in _bk[_bk.stock_code.isin(BLANK_OK)].groupby("period").stock_code.nunique().items()},
                "이익 합(조)": r(_bk.loc[_bk.stock_code.isin(BLANK_OK), "ni"].sum() / 1e12, 3),
                "최근 4분기 이익 대비 최대(%)": r((100 * _bk_ttm / Q.ttm).loc["2016Q4":"2023Q4"].abs().max(), 3)}
    _hq = q[q.stock_code.isin(HOLD_ALL)]
    FIN_D = pd.DataFrame({"기타 금융업 비금융 판정 회사 수": _hq.groupby("period").stock_code.nunique(),
                          "그 TTM 몫(%)": 100 * _h(HOLD_ALL) / Q.ttm}).loc["2016Q4":"2023Q4"]                                    # (라)
    FINCHK = {"(가) 집계 직전 표의 금융 판정 회사": len(FIN_LEAK), "(다) 업종 칸이 빈 회사(예외 밖, 분기 합)": int(FIN_C.sum()),
              "(다) 업종 칸이 빈 회사 코드(예외 밖)": sorted(set(_bk.stock_code) - set(BLANK_OK)), "(다) 예외(L080)": FIN_C_OK,
              "(라) 기타 금융업 비금융 판정(정의상 회사 수)": len(HOLD_ALL), "통과": bool(len(FIN_LEAK) == 0 and FIN_C.sum() == 0)}
    print("금융업 검사 (나) 빼진 금융 판정 회사:"); print(FIN_B.round(2).T.to_string())
    print("금융업 검사 (라) 기타 금융업 비금융 판정:"); print(FIN_D.round(1).T.to_string())
    print("금융업 검사:", FINCHK)
    assert FINCHK["통과"], "금융업 검사 (다) 실패 — 업종 칸이 빈 회사가 있다. 멈추고 보고(SPEC v7 10절 5번)"

    def peak_rules(d0, d1, q0, q1):   # ① 최고 종가일이 든 분기 ② 최고일에서 달력 날수로 가장 가까운 분기말(같으면 앞) ③ 분기말 ECOS 시가총액이 가장 큰 분기
        w_ = daily.loc[d0:d1]; pk = w_.idxmax()          # 같은 종가가 둘이면 idxmax는 이른 날
        qs_ = pd.period_range(q0, q1, freq="Q")
        dist = pd.Series([abs((p.end_time.normalize() - pk).days) for p in qs_], index=qs_)
        return {"고점일": str(pk.date()), "고점 종가": r(w_.max()), "①": pd.Period(pk, "Q"), "②": dist.idxmin(), "③": T.loc[q0:q1, "mcap"].idxmax()}
    PK = {"이번": peak_rules("2025-01-01", str(daily.index[-1].date()), "2025Q1", str(LAST)),
          "2019~21": peak_rules("2020-01-01", "2021-12-31", "2020Q1", "2021Q4"),
          "2016~17": peak_rules("2017-01-01", "2017-12-31", "2017Q1", "2017Q4")}
    print("고점 규칙:", {g: {k: str(v) for k, v in d.items()} for g, d in PK.items()})
    assert all(PK["이번"][k] == END for k in "①②③"), f"고점 규칙 셋이 이번 국면에서 {END}를 주지 않는다 — 멈추고 보고"

    def bridge_q(s, e):   # 다리 표(BR)와 같은 식, (시작, 끝)을 받는 꼴
        s, e = pd.Period(s, "Q"), pd.Period(e, "Q")
        if not e > s or s not in T.index or e not in T.index or T.loc[[s, e], ["ttm", "two_ttm"]].isna().any().any():
            return {"표시": "자료 없음"}
        d_tot, d_two = T.loc[e, "ttm"] - T.loc[s, "ttm"], T.loc[e, "two_ttm"] - T.loc[s, "two_ttm"]
        return {"늘어난 이익(조)": d_tot, "두 회사 증가(조)": d_two, "두 회사 기여도(%)": 100 * d_two / d_tot if d_tot > 0 else np.nan,
                "늘어난 이익 ÷ 시작 이익(%)": 100 * d_tot / T.loc[s, "ttm"],
                "시작 두 회사 비중(%)": 100 * T.loc[s, "two_ttm"] / T.loc[s, "ttm"], "끝 두 회사 비중(%)": 100 * T.loc[e, "two_ttm"] / T.loc[e, "ttm"],
                "표시": "" if d_tot > 0 else "읽지 않음"}
    _spec = ([("2019~21", "대표", "2019Q4", "2021Q4", True), ("2019~21", "시작 −1분기", "2019Q3", "2021Q4", True),
              ("2019~21", "시작 +1분기", "2020Q1", "2021Q4", True), ("2019~21", "같은 길이", "2019Q4", "2021Q2", True)]
             + [("2019~21", f"고점 규칙 {k}", "2019Q4", str(PK["2019~21"][k]), True) for k in "①②③"]
             + [("2019~21", "첫 한 해", "2019Q4", "2020Q4", False),
                ("2016~17", "대표", "2016Q4", "2017Q4", True), ("2016~17", "시작 −1분기", "2016Q3", "2017Q4", True),
                ("2016~17", "시작 +1분기", "2017Q1", "2017Q4", True)]
             + [("2016~17", f"고점 규칙 {k}", "2016Q4", str(PK["2016~17"][k]), True) for k in "①②③"]
             + [("이번", "대표", PHASE_Q[0], PHASE_Q[1], True), ("이번", "시작 −1분기", STARTS_Q[0], PHASE_Q[1], True),
                ("이번", "시작 +1분기", STARTS_Q[2], PHASE_Q[1], True), ("이번", "첫 한 해", PHASE_Q[0], "2025Q4", False),
                ("2019~21", "탐색(규칙 밖)", "2020Q2", "2021Q4", False), ("2019~21", "탐색(규칙 밖)", "2019Q3", "2021Q3", False)])
    _rows = {}
    for g_, nm, s_, e_, jd in _spec:   # 같은 묶음·시작·끝이면 한 줄로 합치고 이름을 나란히
        k_ = (g_, s_, e_)
        if k_ in _rows:
            _rows[k_]["줄"] += " · " + nm; _rows[k_]["판정에 넣음"] |= jd
        else:
            _rows[k_] = {"묶음": g_, "줄": nm, "시작": s_, "끝": e_, "판정에 넣음": jd}
    PTC = pd.DataFrame([{**v, **bridge_q(v["시작"], v["끝"])} for v in _rows.values()])
    assert PTC[(PTC["묶음"] == "이번") & PTC["줄"].str.startswith("대표")]["두 회사 기여도(%)"].iloc[0] == \
        BR.loc["최근 4분기 이익(조, 금융업 제외)", "두 회사 기여도(%)"], "이번 대표 줄이 다리 표와 다르다 — 멈추고 보고"
    _hand = PTC[(PTC["시작"] == "2019Q4") & (PTC["끝"] == "2021Q4")].iloc[0]
    print(f"손 계산 대조 2019Q4→2021Q4: 늘어난 이익 {_hand['늘어난 이익(조)']:.2f}조 · 두 회사 {_hand['두 회사 증가(조)']:.2f}조")

    def past_verdict(g_):   # SPEC v7 §4 두 회사 4·6번 + 대조표 F3(역전·공집합·문턱 '이상')
        J = PTC[PTC["판정에 넣음"]]
        vp = J[(J["묶음"] == g_) & J["두 회사 기여도(%)"].notna()]["두 회사 기여도(%)"]
        vc = J[(J["묶음"] == "이번") & J["두 회사 기여도(%)"].notna()]["두 회사 기여도(%)"]
        unread = J[(J["묶음"] == g_) & J["두 회사 기여도(%)"].isna()][["줄", "시작", "끝", "표시"]].to_dict("records")
        if vp.empty or vc.empty:
            return {"판정": "판정 못 함", "읽지 못한 줄": unread, "통과": False}
        gap = vc.min() - vp.max()
        v_ = ("작았다" if gap >= 10 else "차이가 작다" if gap > 0 else "앞선 상승이 더 컸다" if vp.min() > vc.max() else "구간에 따라 다르다")
        return {"판정": v_, "앞선 가장 큰 값(%)": r(vp.max(), 2), "이번 가장 작은 값(%)": r(vc.min(), 2), "격차(%p, 반올림 전 값으로 판정)": r(gap, 2),
                "앞선 범위(%)": [r(vp.min(), 1), r(vp.max(), 1)], "이번 범위(%)": [r(vc.min(), 1), r(vc.max(), 1)], "읽은 줄 수": int(len(vp)),
                "읽지 못한 줄": unread, "통과": v_ == "작았다"}
    PV = {g_: past_verdict(g_) for g_ in ("2019~21", "2016~17")}
    PV["쓰는 말(4절 9번)"] = ("앞선 두 상승과 달리" if PV["2019~21"]["통과"] and PV["2016~17"]["통과"] else
                           "2019~21년 상승과 달리" if PV["2019~21"]["통과"] else "'달리'를 쓰지 않는다")
    _rep = PTC[(PTC["묶음"] == "2019~21") & PTC["줄"].str.startswith("대표")].iloc[0]
    PV["대표 줄 값(4절 10번, 2019Q4→2021Q4, %)"] = r(_rep["두 회사 기여도(%)"], 1)
    _fy = PTC[PTC["줄"].str.contains("첫 한 해")].set_index("묶음")
    PV["첫 한 해 쌍(4절 5번, 판정 없음)"] = {g_: {"두 회사 기여도(%)": r(_fy.loc[g_, "두 회사 기여도(%)"], 1), "늘어난 이익(조)": r(_fy.loc[g_, "늘어난 이익(조)"], 2)} for g_ in ("2019~21", "이번")}
    print(PTC.round(2).to_string(index=False)); print("두 회사 기여도 판정:", PV)
    PAST_OUT = {"financial_check": {**FINCHK, "(나)": {str(k): [int(v["금융 판정 회사 수"]), r(v["금융 판정 회사 이익(조)"], 2)] for k, v in FIN_B.iterrows()},
                                    "(다) 분기별": {str(k): int(v) for k, v in FIN_C.items()},
                                    "(라)": {str(k): [None if pd.isna(v.iloc[0]) else int(v.iloc[0]), r(v.iloc[1], 1)] for k, v in FIN_D.iterrows()}},
                "peak_rules": {g_: {k: str(v) for k, v in d.items()} for g_, d in PK.items()},
                "rows": [{k: (r(v, 2) if isinstance(v, (float, np.floating)) else bool(v) if isinstance(v, (bool, np.bool_)) else v) for k, v in row.items()}
                         for row in PTC.to_dict("records")],
                "verdict": PV}
    ckpt_save('s09', ['BR', 'END', 'HOLD_ALL', 'LAST', 'PAST_OUT', 'PHASE_Q', 'Q', 'STARTS_Q', 'T', 'daily', 'e_', 'fin_out', 'g_', 'k', 'p', 'q', 'row', 'v'])
else:
    globals().update(ckpt_load('s09'))

# %%
# (3) 겹친 몫 뺀 2025년 말 값 — COMB와 같은 계산을 (시작, 끝)을 받는 꼴로. 끝 2026Q2는 다시 내어 기존 값과 대조
E25 = pd.Period("2025Q4", "Q")
OVB = {"본값": (False, "ttm", None), "겹친 몫만 뺌": (True, "ttm", ovt), "1분기 지연만": (False, "ttm_lag1", None),
       "1분기 지연 + 겹친 몫 뺌": (True, "ttm_lag1", ovt1), "이익만 뺌(시총 그대로)": (False, "ttm", ovt)}
def ov_row(b_, s0_, e_):
    sub_m, ecol, osub = OVB[b_]; s0_, e_ = pd.Period(s0_, "Q"), pd.Period(e_, "Q")
    m0, m1 = (T.loc[s0_, "mcap_x"] - ovmc[s0_], T.loc[e_, "mcap_x"] - ovmc[e_]) if sub_m else (T.loc[s0_, "mcap_x"], T.loc[e_, "mcap_x"])
    e0, e1 = (T.loc[s0_, ecol] - osub[s0_], T.loc[e_, ecol] - osub[e_]) if osub is not None else (T.loc[s0_, ecol], T.loc[e_, ecol])
    if min(m0, m1, e0, e1) <= 0:
        return {"이익 몫(%)": np.nan, "읽지 않음": "이익 또는 시가총액이 0 이하"}
    d_ = decomp(m0, m1, e0, e1); d_.pop("판정"); d_.pop("PER 몫(%)")
    d_["읽지 않음"] = "시가총액 변화 0.1 이하" if abs(d_["Δln 시총"]) <= 0.1 else ""
    return d_
for s_ in STARTS_Q:   # 끝 2026Q2 다시 내기 — 기존 열두 값과 끝자리까지
    for b_ in COMB.columns:
        assert ov_row(b_, s_, END)["이익 몫(%)"] == COMB.loc[s_, b_], ("끝 2026Q2 다시 내기 불일치 — 멈춤", s_, b_)
assert ov_row("이익만 뺌(시총 그대로)", PHASE_Q[0], END)["이익 몫(%)"] == d_ov_e["이익 몫(%)"], "이익만 뺌 86.3% 다시 내기 불일치 — 멈춤"
assert r(ov_row("본값", PHASE_Q[0], E25)["이익 몫(%)"], 1) == XMAIN["종료 시점별 이익 기여도(%) 시작 " + PHASE_Q[0]][str(E25)], "본값 끝 2025Q4가 46.9%와 다르다 — 멈춤"
assert abs(ovt[E25] / (2 * EQG["2025"][0] / 1e6) - 1) < 1e-9, "네 분기 합 검사: 2025Q4 겹친 이익 ≠ 2 × 2025 보고 지분법손익"
assert abs(ovt[p0] / (2 * EQG["2024"][0] / 1e6) - 1) < 1e-9, "네 분기 합 검사: 2024Q4 겹친 이익 ≠ 2 × 2024 보고 지분법손익"
def ov_mark(a_, b_):   # SPEC v7 §4 겹친 몫 3번(대조표 F3: 문턱 '10%p 이상')
    if a_["읽지 않음"] or b_["읽지 않음"]:
        return "읽지 않음", np.nan
    g_ = b_["이익 몫(%)"] - a_["이익 몫(%)"]
    return ("성립" if g_ >= 10 else "차이 작음" if g_ > 0 else "뒤집힘"), g_
ovr, MK = [], {}
for b_ in list(COMB.columns) + ["이익만 뺌(시총 그대로)"]:
    for s_ in (STARTS_Q if b_ != "이익만 뺌(시총 그대로)" else [PHASE_Q[0]]):
        a_, z_ = ov_row(b_, s_, E25), ov_row(b_, s_, END)
        mk, g_ = ov_mark(a_, z_); MK[(b_, s_)] = mk
        ovr.append({"기준": b_, "시작": s_, "끝 2025Q4 이익 기여도(%)": a_["이익 몫(%)"], "끝 2026Q2 이익 기여도(%)": z_["이익 몫(%)"],
                    "격차(%p)": g_, "표시": mk, "2025Q4 읽지 않음": a_["읽지 않음"], "2026Q2 읽지 않음": z_["읽지 않음"],
                    **{f"{k} 끝 2025Q4": a_.get(k, np.nan) for k in ("Δln 시총", "Δln 이익", "Δln PER")},
                    **{f"{k} 끝 2026Q2": z_.get(k, np.nan) for k in ("Δln 시총", "Δln 이익", "Δln PER")}})
OVR = pd.DataFrame(ovr)
_m1 = MK[("겹친 몫만 뺌", PHASE_Q[0])]; _oth = [MK[("겹친 몫만 뺌", s_)] for s_ in STARTS_Q if s_ != PHASE_Q[0]]
if _m1 != "성립":
    _sent = "문장을 뺀다 — '순서는 같다' 범위에 겹친 몫 빼기를 넣지 않는다(값은 표에 둔다)"
elif all(o == "성립" for o in _oth):
    _sent = "지주회사 겹친 몫을 빼도 이익이 뒤에 들어온 순서는 같다(한정 없이)"
elif all(o == "읽지 않음" for o in _oth):
    _sent = "본 시작점 한정 문장 — 다른 두 시작점은 둘 다 읽지 않음(대조표 F3)"
elif set(_oth) <= {"성립", "읽지 않음"}:
    _sent = "순서는 같다 + 같은 문장이나 각주에 읽지 않은 시작점과 그 까닭"
else:
    _q = (["시작점을 옮기면 갈린다"] if "뒤집힘" in _oth else ["시작을 옮기면 차이가 작다"]) + (["읽지 않은 시작점과 그 까닭"] if "읽지 않음" in _oth else [])
    _sent = "본 시작점에서는 순서가 같고, " + " · ".join(_q) + " — 그 줄의 두 값을 같은 문단이나 각주에"
OV_VERDICT = {"기준 ① 표시": {s_: MK[("겹친 몫만 뺌", s_)] for s_ in STARTS_Q}, "기준 ① 쓰는 말": _sent,
              "기준 ② 표시(본 시작점)": MK[("이익만 뺌(시총 그대로)", PHASE_Q[0])],
              "기준 ② 한정": ("'겹친 시가총액도 함께 뺐을 때' 한정을 붙인다" if _m1 == "성립" and MK[("이익만 뺌(시총 그대로)", PHASE_Q[0])] != "성립" else "없음"),
              "기준 ③ 표시": {s_: MK[("1분기 지연 + 겹친 몫 뺌", s_)] for s_ in STARTS_Q},
              "기준 ③ 쓰는 말": ("한 분기 늦추기와 겹친 몫 빼기를 함께 걸어도 순서가 같다 — 쓸 수 있음"
                              if all(MK[("1분기 지연 + 겹친 몫 뺌", s_)] == "성립" for s_ in STARTS_Q) else "쓰지 않는다(값만 표에)"),
              "나란히: 본값 표시": {s_: MK[("본값", s_)] for s_ in STARTS_Q}, "나란히: 1분기 지연만 표시": {s_: MK[("1분기 지연만", s_)] for s_ in STARTS_Q}}
print(OVR.round(3).to_string(index=False)); print("겹친 몫 뺀 2025년 말 판정:", OV_VERDICT)
# SPEC v7 §4 겹친 몫 9번: 본 시작점의 본값·1분기 지연만 줄이 '성립'이 아니면 멈추고 보고 — v5 첫 실행에서 1분기 지연만이 '차이 작음'(51.1→58.1%)으로 멈췄고,
# 장부 L081(2026-11-23 사용자 "범위를 좁힌다")로 C03의 '순서는 같다' 범위에서 '실적 한 분기 늦춤'을 뺐다. 본값 줄은 그대로 멈춤 조건이다
assert MK[("본값", PHASE_Q[0])] == "성립", "본 시작점의 본값 줄이 '성립'이 아니다 — 방향 v2 C02 순서 문장이 걸려 있다. 멈추고 보고(SPEC v7 §4 겹친 몫 9번)"
OV_VERDICT["C03 '순서는 같다' 범위(장부 L081)"] = ("본값 · 금융업 포함 · 세 시작점 · 겹친 몫 빼기"
    + ("" if MK[("겹친 몫만 뺌", PHASE_Q[0])] == "성립" else "(겹친 몫 빼기 제외)")
    + f" — 한 분기 늦춤은 범위 밖: 본 시작점 {MK[('1분기 지연만', PHASE_Q[0])]}, 시작점별 {OV_VERDICT['나란히: 1분기 지연만 표시']}")
print(OV_VERDICT["C03 '순서는 같다' 범위(장부 L081)"])
OV_PER = {str(p): (T.loc[p, "mcap_x"] - ovmc[p]) / (T.loc[p, "ttm"] - ovt[p]) for p in (p0, E25, p1)}
print("겹친 몫 뺀 PER(TTM):", {k: round(v, 2) for k, v in OV_PER.items()}, "· 본값 PER(TTM):", {str(p): round(T.loc[p, "per_x"], 2) for p in (p0, E25, p1)})
OV25_OUT = {"겹친 이익 TTM(조)": {str(p): r(ovt[p], 2) for p in (p0, E25, p1)},
            "지주회사 시총 2025Q4": {k: r(v, 1) for k, v in OVM.loc[E25].items()},
            "겹친 몫 뺀 PER(TTM) 배": {k: r(v, 2) for k, v in OV_PER.items()},
            "네 분기 합 검사": {"2025Q4 겹친 이익(조)": r(ovt[E25], 4), "2 × 2025 보고 지분법손익(조)": r(2 * EQG["2025"][0] / 1e6, 4)},
            "rows": json.loads(OVR.round(3).to_json(orient="records", force_ascii=False)), "verdict": OV_VERDICT}

# %% [markdown]
# ### 3.7 돈이 몰렸나 — 비율로 본다
# 수준(조 원)은 시장이 커진 만큼 커지므로 코스피 시가총액 대비 비율로 바꾸고 2007·2021 꼭대기와 비교한다. 예탁금·신용융자·시가총액 모두 **월말 값**.
# 투자자예탁금은 코스피·코스닥을 가리지 않는 합계라 코스피 시가총액 대비 비율은 과대 추정 쪽이다(한계). 신용융자는 유가증권(코스피) 열만 쓴다.

# %%
fx = pd.read_excel(RAW / "freesis" / "증시자금추이.xlsx", header=None, skiprows=3)
fx = fx[fx[0].astype(str).str.match(r"\d{4}/\d{2}/\d{2}")]
fx.columns = ["date", "deposit", "deriv", "rp", "unpaid", "forced", "forced_pct"]
fx["date"] = pd.to_datetime(fx.date)
fx["deposit"] = pd.to_numeric(fx.deposit.astype(str).str.replace(",", ""), errors="coerce")
dep = fx.sort_values("date").groupby(fx.date.dt.to_period("M")).deposit.last()

cr = pd.read_excel(RAW / "freesis" / "신용공여잔고추이.xlsx", header=None, skiprows=4)
cr = cr[cr[0].astype(str).str.match(r"\d{4}/\d{2}/\d{2}")]
cr.columns = ["date", "margin_all", "margin_kospi", "margin_kosdaq", "short_all", "short_kospi", "short_kosdaq", "ipo", "pledge"]
cr["date"] = pd.to_datetime(cr.date)
for c in ("margin_all", "margin_kospi", "margin_kosdaq"):
    cr[c] = pd.to_numeric(cr[c].astype(str).str.replace(",", ""), errors="coerce")
crm = cr.sort_values("date").groupby(cr.date.dt.to_period("M"))[["margin_all", "margin_kospi", "margin_kosdaq"]].last()

# 단절 점검(진단용 — 50%는 판정 임계가 아니고, 50% 미만이라고 단절이 없다는 뜻도 아니다)
chg = crm.pct_change()
top = chg.margin_kospi.abs().sort_values(ascending=False).head(10).index
BRK = pd.DataFrame({"유가 전월비(%)": 100 * chg.margin_kospi[top], "코스닥 전월비(%)": 100 * chg.margin_kosdaq[top],
                    "전체 전월비(%)": 100 * chg.margin_all[top], "유가 월말(조)": crm.margin_kospi[top] / 1e6}).sort_index()
print(BRK.round(1).to_string())
print("|전월비| > 50%인 달:", [str(p) for p in chg.index[chg.margin_kospi.abs() > 0.5]])
print("전체 − (유가 + 코스닥) 최대 차이(백만원):", float((crm.margin_all - crm.margin_kospi - crm.margin_kosdaq).abs().max()))
print("2023.04→05(미수금이 두 배가 된 달) 유가 신용융자 월말(조):", (crm.margin_kospi.loc["2023-03":"2023-06"] / 1e6).round(2).to_dict())

C = pd.DataFrame({"회전율(%)": M.kospi_turnover,
                  "예탁금/시총(%)": 100 * dep / 1e6 / M.kospi_mcap,
                  "신용융자/시총(%)": 100 * crm.margin_kospi / 1e6 / M.kospi_mcap}).loc["2005-01":"2026-09"]
peaks = pd.DataFrame({"2007 최고": C.loc["2007"].max(), "2021 최고": C.loc["2021"].max(),
                      "2025.01~2026.09 최고": C.loc["2025-01":].max(),
                      "그 달": C.loc["2025-01":].idxmax().astype(str), "2026.09": C.loc["2026-09"]})
peaks["2021 대비(배)"] = peaks["2025.01~2026.09 최고"] / peaks["2021 최고"]
print(peaks.round(2).to_string())

# %% [markdown]
# ### 3.8 상자 — 그때 시장의 기대는? (기대치, 판정에 쓰지 않음)
# (a) 리포트에 인용된 코스피 12개월 선행 PER — 각 값이 원문 파일 해당 행에 그대로 있는지 검사한다. (b) 선행 EPS 방향 · (c) 2026년 순이익 컨센서스는 고정 문구. (d) ECOS PER과 1분기 지연 근사 PER(현재 자료로 만든 것, 지배 환산 추정)의 겹침.

# %%
BOX = pd.read_csv(RAW / "quotes" / "box_12mf.csv")
EXC = RAW / "quotes" / "box_excerpts.csv"   # 공개 저장소: 증권사 보고서 원문 대신 인용한 줄만 둔다(장부 L100)
if (RAW / "quotes" / "txt").exists():       # 원문이 있으면 인용 줄을 원문에서 다시 뽑는다
    _ln = lambda f, n: (RAW / "quotes" / "txt" / f).read_text().split("\n")[n - 1]
    _ex = [(bx.파일, bx.행) for bx in BOX.itertuples()] + [("10_대신_20260617.txt", 23)]
    pd.DataFrame([{"파일": f, "행": n, "원문줄": _ln(f, n)} for f, n in dict.fromkeys(_ex)]).to_csv(EXC, index=False)
EXL = pd.read_csv(EXC).set_index(["파일", "행"])["원문줄"]
for bx in BOX.itertuples():
    assert bx.원문 in EXL[(bx.파일, bx.행)], (bx.파일, bx.행)
print(BOX[["기준일", "증권사", "값_배", "근사", "파일", "행"]].to_string(index=False))
assert "6월 15일 1,056.4p로 레벨업" in EXL[("10_대신_20260617.txt", 23)]
print('(b) 대신 2026-06-17: "12M Fwd EPS도 3월말 666.6p, 4월말 926.8p에서 6월 15일 1,056.4p로 레벨업" (10_대신_20260617.txt 23행)')
print("(c) 2026년 순이익 컨센서스: 대신 6/1 반도체 551조 + 비반도체 223조(pdf 07 p19), 6/17 605조 + 227조(txt 10 16행)")
BOXD = T.loc[["2025Q3", "2025Q4", "2026Q2"], ["per_ecos", "per_lag1_ctrl"]].copy()
BOXD["차이(배)"] = (BOXD.per_lag1_ctrl - BOXD.per_ecos).abs()
print("(d) ECOS PER vs 1분기 지연 근사 PER(현재 자료, 금융 포함 수집분 × 비금융 2025 지배 비율 — 추정):"); print(BOXD.round(2).to_string())
print("    ECOS PER 산식 각주는 원문 미확인(D5) — 겹침은 일부 시점의 숫자 일치이지 산식 확인이 아니다.")

# %%
INK, MUTED, GRID = "#1f2328", "#59636e", "#d8dee4"
BLUE, ORANGE, GRAY = "#2f6fdf", "#d9730d", "#8c959f"
def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(GRID); ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=MUTED, labelsize=9); ax.grid(axis="y", color=GRID, lw=0.6); ax.set_axisbelow(True)

# %% [markdown]
# ## 4. 그림
# 제목은 결과를 요약한다 — 그림 2 제목은 3.4의 숫자에서 만든다(숫자·고점 분기만 자동, 문장 틀은 고정).

# %%
# 그림 1 — 세 국면 연간 분해
f1 = FIG1[FIG1["이익 기준"] != "실현(KRX 수준)"]
phs = list(PHASES_A)
x = np.arange(len(phs)); w = 0.19
fig, ax = plt.subplots(figsize=(8.4, 4.6)); style(ax)
spec = [("실현(KRX 연쇄)", "Δln 이익", BLUE, 1.0, None, "이익(실적치)"),
        ("실현(KRX 연쇄)", "Δln PER", ORANGE, 1.0, None, "PER 변화(잔차: 시총은 금융업 포함, 이익은 제외)"),
        ("그때 공시(ECOS)", "Δln 이익", BLUE, 0.35, "//", "이익(한국거래소 PER 역산 · 참고)"),
        ("그때 공시(ECOS)", "Δln PER", ORANGE, 0.35, "//", "PER 변화(한국거래소 PER · 참고)")]
for i, (b, col, c, al, ht, lab) in enumerate(spec):
    g = f1[f1["이익 기준"] == b].set_index("국면").loc[phs]
    v, lo, hi = g[col].to_numpy(), g[col + " 최소"].to_numpy(), g[col + " 최대"].to_numpy()
    xs = x + (i - 1.5) * w
    ax.bar(xs, v, w * 0.92, color=c, alpha=al, hatch=ht, edgecolor=c, label=lab)
    ax.errorbar(xs, v, yerr=[v - lo, hi - v], fmt="none", ecolor=INK, elinewidth=0.8, capsize=2.5)
ax.axhline(0, color=MUTED, lw=0.8)
ax.set_xticks(x); ax.set_xticklabels([f"{p}\n{PHASES_A[p][0]}→{PHASES_A[p][1]}" for p in phs], fontsize=9)
ax.set_ylabel("로그 변화", color=MUTED)
ax.set_title("앞의 두 상승은 이익 기여도가 컸고, 이번(연간 2024→2025)은 이익과 PER 변화(잔차)가 반반이다", fontsize=11, color=INK, loc="left")
lo_, hi_ = ax.get_ylim(); ax.set_ylim(lo_, hi_ + 0.45 * (hi_ - lo_))   # 범례 자리
ax.legend(frameon=False, fontsize=7.8, ncol=2, loc="upper left")
fig.text(0.01, 0.01, "이익: 한국거래소 12월 결산 상장사 연결 순이익(같은 표본 전년비 연쇄, 금융 제외 — 2016·2017은 숫자 대조로, 2018·2020·2021은 별도 집계로 추정). "
         "시총·PER: ECOS 12월(금융 포함). 오차선: 시작 1년 앞뒤 범위.", fontsize=6.6, color=MUTED)
fig.tight_layout(rect=(0, 0.05, 1, 1)); fig.savefig(OUT / "fig1_decomp_annual.png"); plt.show()

# %%
# 그림 1b — 첫 한 해끼리 견주기(v5.2, 골격 v15 그림 2 명세). 값은 3.5 첫 한 해 표(FY)와 그림 1 표(FIG1)에서만 읽는다 — 새 계산 없음
_fyr = FY.set_index(["줄", "이익 기준"])["이익 몫(%)"].round(3)
_f1r = FIG1.set_index(["국면", "이익 기준"])["이익 몫(%)"].round(3)
_K, _L = "실현(KRX 연쇄)", "실현(KRX 수준)"
FB = [  # (묶음, 이름, 막대 값, 점 값, 강조)
    (0, "앞선 상승\n2019→2020", _fyr[("앞선 상승 첫 한 해", _K)], _fyr[("앞선 상승 첫 한 해", _L)], True),
    (0, "이번 상승\n2024→2025", _fyr[("이번 상승 첫 한 해", _K)], _fyr[("이번 상승 첫 한 해", _L)], True),
    (1, "2018→2020", _fyr[("앞선 상승 시작 한 해 앞당김", _K)], _fyr[("앞선 상승 시작 한 해 앞당김", _L)], False),
    (1, "2023→2025", _fyr[("이번 상승 시작 한 해 앞당김", _K)], _fyr[("이번 상승 시작 한 해 앞당김", _L)], False),
    (2, "앞선 상승 전체\n2019→2021", _fyr[("앞선 상승 전체", _K)], _fyr[("앞선 상승 전체", _L)], False),
    (2, "2016→2017\n(한 해짜리 국면)", _f1r[("국면 1", _K)], _f1r[("국면 1", _L)], False),
    (2, "이번 상승 전체", None, None, False)]
_v = FY_VERDICT
if not _v["제 시작 해에서 끊은 첫 한 해가 두 기준 모두 같은 띠"]:
    raise SystemExit("그림 1b: 첫 한 해가 같은 띠가 아니다 — '닮았다' 제목을 쓰지 않고 멈춘다(골격 v15 명세)")
# v4.11(장부 L121): 그림 안 제목은 낱말로 — 문장 설명은 Word 그림 설명 줄에만. 위 멈춤 검사는 그대로 둔다
FB_TITLE = "상승 국면별 이익 기여도(연간, %) — 첫 한 해 · 시작 한 해 앞 · 국면 전체"
xs_, xpos = [], 0.0
for i, (g, *_r) in enumerate(FB):
    if i and g != FB[i - 1][0]: xpos += 0.7
    xs_.append(xpos); xpos += 1.0
fig, ax = plt.subplots(figsize=(8.8, 4.8)); style(ax)
ax.axhspan(0, 100, color=BLUE, alpha=0.07, lw=0)
ax.text(np.mean(xs_[1:3]), 92, "0~100%:\n이익·PER 함께 상승", fontsize=7.4, color=MUTED, ha="center", va="top")
for y_ in (0, 100): ax.axhline(y_, color=MUTED, lw=0.8)
for x_, (g, lab, bv, dv, hl) in zip(xs_, FB):
    if bv is None:
        ax.text(x_, 15, "2026년 연간\n자료 없음", fontsize=7.6, color=MUTED, ha="center", va="bottom"); continue
    ax.bar(x_, bv, 0.62, color=BLUE if hl else MUTED, alpha=1.0 if hl else 0.55)
    ax.plot(x_, dv, "o", mfc="none", mec=INK, ms=6, mew=1.1)
    ax.text(x_, (max(bv, dv) + 8) if bv >= 0 else (min(bv, dv) - 8), f"{bv:.1f}", fontsize=8, color=INK, ha="center", va="bottom" if bv >= 0 else "top")
ax.set_xticks(xs_); ax.set_xticklabels([f[1] for f in FB], fontsize=8)
ax.set_ylim(-200, 320); ax.set_ylabel("이익 기여도(%)", color=MUTED, fontsize=8.5)
for gx, gl in ((np.mean(xs_[0:2]), "첫 한 해"), (np.mean(xs_[2:4]), "시작 한 해 앞"), (np.mean(xs_[4:7]), "국면 전체")):
    ax.text(gx, 312, gl, fontsize=8, color=INK, ha="center", va="top")
ax.set_title(FB_TITLE, fontsize=9.6, color=INK, loc="left", wrap=True)
fig.text(0.01, 0.055, "자료: 한국거래소·상장회사협의회 결산실적(연쇄 이익), 한국은행 ECOS 연말 시가총액(금융업 포함). 이익 기여도 = 이익의 로그 변화 ÷ 연말 시가총액의 로그 변화.", fontsize=6.8, color=MUTED)
fig.text(0.01, 0.01, "주: 1) PER 항은 잔차 2) 속 빈 점은 발표 수준 기준 3) 2019~2021년 값은 시작 해에 따라 75.5~898.2%(둘째 해 2020~2021년만 재면 898.2%) "
         "4) 2016~17년은 한 해짜리라 첫 한 해와 전체가 같은 값.", fontsize=6.4, color=MUTED, wrap=True)
fig.tight_layout(rect=(0, 0.09, 1, 1)); fig.savefig(OUT / "fig1b_first_year.png"); plt.show()
_kn_rows = {(r_["줄"], r_["이익 기준"]): r_["이익 몫(%)"] for r_ in FY_OUT["rows"]}
for g, lab, bv, dv, hl in FB:   # 그린 값 = 표 값(끝자리까지)
    if bv is None: continue
    assert bv in _kn_rows.values() or bv in set(_f1r.values), ("그림 1b 막대 값이 표에 없다", lab, bv)
    assert dv in _kn_rows.values() or dv in set(_f1r.values), ("그림 1b 점 값이 표에 없다", lab, dv)
print("그림 1b 제목:", FB_TITLE)

# %%
# 그림 2 — 이번 국면 분기 누적 경로 (v4.7: 시가총액·이익 모두 금융업 제외 → PER 항 = PER(TTM) 변화)
qs = [str(p) for p in T.loc[STARTS_Q[0]:END].index]; xi = {k: i for i, k in enumerate(qs)}
fig, ax = plt.subplots(figsize=(8.4, 4.4)); style(ax)
for s in STARTS_Q:
    g = P[(P["시작"] == s) & P["분기"].isin(qs)]; xs = [xi[k] for k in g["분기"]]
    main = s == PHASE_Q[0]
    lw, al = (2.2, 1.0) if main else (0.9, 0.45)
    ax.plot(xs, g["Δln 시총"], color=INK, lw=lw, alpha=al, label="시가총액" if main else None)
    ax.plot(xs, g["Δln 이익"], color=BLUE, lw=lw, alpha=al, marker="o" if main else None, ms=3.5, label="이익(최근 4분기)" if main else None)
    ax.plot(xs, g["Δln PER"], color=ORANGE, lw=lw, alpha=al, marker="o" if main else None, ms=3.5, label="PER(TTM)" if main else None)
ax.axhline(0, color=MUTED, lw=0.8)
ax.set_xticks(range(len(qs))); ax.set_xticklabels(qs, fontsize=8.5)
ax.set_ylabel("각 시작 시점 대비 누적 로그 변화\n(0.69 = 2배, 1.10 = 3배)", color=MUTED)
FIG2_TITLE = f"시가총액·이익·PER(TTM)의 누적 로그 변화(분기, 금융업 제외, {STARTS_Q[0]}~{END})"   # v4.11(장부 L121): 낱말 제목
ax.set_title(FIG2_TITLE, fontsize=10.5, color=INK, loc="left")
ax.legend(frameon=False, fontsize=8, loc="upper left")
fig.text(0.01, 0.01, f"세 선 모두 금융업 제외. 이익: DART 분기 순이익 합(12월 결산, 금융업 제외, 완결 분기만 — 끝점 {END}, {LAST}는 종료 시점 민감도에만).\n"
         "시총: ECOS 분기말 시총에서 금융업 시총(금융위원회 종목별 합, KIND 금융 판정·우선주 포함)을 뺀 값. 시총에는 이익에서 뺀 비12월 결산사 등이 남아 기업 표본은 완전히 같지 않다.\n"
         f"굵은 선 시작 {PHASE_Q[0]}, 가는 선 시작 {STARTS_Q[0]}·{STARTS_Q[2]}. "
         f"{END} 이익 기여도: 시작 {PHASE_Q[0]} {XMAIN['이익 기여도(%) 시작 ' + PHASE_Q[0]]:.0f}% · {STARTS_Q[0]} {XMAIN['이익 기여도(%) 시작 ' + STARTS_Q[0]]:.0f}% · {STARTS_Q[2]} {XMAIN['이익 기여도(%) 시작 ' + STARTS_Q[2]]:.0f}%.\n"
         "한국거래소 결산실적과의 이익 차이: " + " · ".join(f"{y}년 {v:+.2f}%" for y, v in zip(check.loc[check['방식'].str.startswith('②'), '연도'], check.loc[check['방식'].str.startswith('②'), '차이(%)'])) + "(부록 B).",
         fontsize=6.4, color=MUTED, linespacing=1.5)
fig.tight_layout(rect=(0, 0.16, 1, 1)); fig.savefig(OUT / "fig2_path_q.png"); plt.show()

# %%
# 그림 4 (v4.10) — 두 회사가 최근 4분기 이익에서 차지하는 몫(금융업 제외). 제목은 숫자에서 만든다
# v5(SPEC v7 §9-9, 대조표 F1): 분자·분모가 0 이하인 분기는 지우지 않고 빈 값으로 가린다 — 고르기(idxmax·idxmin)와 선에서 빠지고 그림 선이 끊긴다
SH_RAW = (100 * T.two_ttm / T.ttm).loc[:LAST]
_bad = ((T.two_ttm <= 0) | (T.ttm <= 0)).loc[:LAST]
SH = SH_RAW.mask(_bad).loc[SH_RAW.first_valid_index():]
SH_UNREAD = [str(p) for p in SH.index if _bad[p]]
assert str(SH.index[0]) == "2016Q4", f"두 회사 비중 계열 첫 분기가 2016Q4가 아니다: {SH.index[0]} — 멈추고 보고"
assert not [p for p in SH_UNREAD if p >= "2024Q1"], f"2024Q1~{LAST}에 0 이하 분기 — 멈추고 보고: {SH_UNREAD}"
def _fig4_title(S):
    mx_, mn_ = S.idxmax(), S.loc["2023Q1":"2024Q4"].idxmin()
    return (f"두 회사의 이익 비중은 {mn_.year}년 {mn_.quarter}분기 {S[mn_]:.0f}%에서 {LAST.year}년 {LAST.quarter}분기 {S[LAST]:.0f}%로 뛰었다"
            + (f" — {S.index[0].year}년 이후 가장 높다" if mx_ == LAST else ""))
_mx, _mn24 = SH.idxmax(), SH.loc["2023Q1":"2024Q4"].idxmin()
_pre = SH.loc[:"2022Q4"]
FIG4_TITLE = "두 회사(삼성전자·SK하이닉스) 이익 비중(최근 4분기 합, 금융업 제외, %)"   # v4.11(장부 L121): 낱말 제목, 옛 문장 제목은 아래 print로만
print("두 회사 비중 읽지 않은 분기(분자·분모 0 이하):", SH_UNREAD or "없음", "· 옛 문장 제목:", _fig4_title(SH), "· 0 이하 분기로 옛 제목 바뀜:", _fig4_title(SH) != _fig4_title(SH_RAW.dropna()))
_ov = {str(p): r(v, 1) for p, v in CON["두 회사 몫(4분기 합, %)"].items()}
assert all(r(SH[pd.Period(k, "Q")], 1) == v for k, v in _ov.items()), "비중 계열이 two_share_ttm과 다르다 — 멈추고 보고"
SH_FULL = {str(p): r(v, 1) for p, v in SH.items()}
fig, ax = plt.subplots(figsize=(8.4, 3.9)); style(ax)
ax.plot(SH.index.to_timestamp(how="end"), SH.values, color=BLUE, lw=1.8, marker="o", ms=2.8)
ax.axvspan(pd.Period(PHASE_Q[0]).to_timestamp(how="end"), pd.Period(PHASE_Q[1]).to_timestamp(how="end"), color=ORANGE, alpha=0.12, lw=0)
for p_ in (_mn24, LAST, _pre.idxmax()):
    ax.annotate(f"{p_} {SH[p_]:.0f}%", (p_.to_timestamp(how="end"), SH[p_]), textcoords="offset points", xytext=(0, -14 if p_ == _mn24 else 7), ha="center", fontsize=7.5, color=INK)
ax.set_ylabel("두 회사 몫(%)", color=MUTED); ax.set_ylim(0, max(100, SH.max() * 1.15))
ax.set_title(FIG4_TITLE, fontsize=10.5, color=INK, loc="left")
fig.text(0.01, 0.01, f"삼성전자·SK하이닉스 최근 4분기 순이익 합 ÷ 금융업 제외 12월 결산 상장사 최근 4분기 순이익 합(DART, 분기). 음영: {PHASE_Q[0]}~{PHASE_Q[1]}.", fontsize=6.6, color=MUTED)
fig.tight_layout(rect=(0, 0.04, 1, 1)); fig.savefig(OUT / "fig4_two_share.png"); plt.show()
print(FIG4_TITLE); print(SH.round(1).to_string())

# %%
# 그림 3 — 돈이 몰렸나
fig, axes = plt.subplots(3, 1, figsize=(8.4, 6.6), sharex=True)
for ax, col in zip(axes, C.columns):
    style(ax)
    t = C.index.to_timestamp()
    ax.plot(t, C[col], color=BLUE, lw=1.4)
    for yr, ls in (("2007", ":"), ("2021", "--")):
        ax.axhline(C.loc[yr, col].max(), color=GRAY, lw=0.9, ls=ls)
        ax.text(t[0], C.loc[yr, col].max(), f" {yr} 최고", fontsize=7, color=MUTED, va="bottom")
    ax.axvspan(pd.Timestamp("2024-12-01"), pd.Timestamp("2026-06-30"), color=ORANGE, alpha=0.12, lw=0)
    ax.set_title(col, fontsize=9.5, color=INK, loc="left")
fig.suptitle("세 자금 지표 모두 2021년 꼭대기 아래 — 2007년 대비로는 회전율만 낮다", fontsize=11, color=INK, x=0.01, ha="left")
fig.text(0.01, 0.01, "회전율·시총: ECOS(월). 예탁금(코스피·코스닥 합계 → 과대 쪽)·신용융자(유가증권): 금융투자협회 FreeSIS, 월말. 음영: 2024.12~2026.06.",
         fontsize=6.6, color=MUTED)
fig.tight_layout(rect=(0, 0.03, 1, 0.96)); fig.savefig(OUT / "fig3_heat.png"); plt.show()

# %% [markdown]
# ## 5. 핵심 숫자 저장

# %%
def recs(df, n=2):
    return json.loads(df.round(n).to_json(orient="records", force_ascii=False))
KEY = {
    "src_sha256": {"notebook_src.py": SRC_SHA, "manifest.json": hashlib.sha256(MANIFEST.read_bytes()).hexdigest(),
                   **{f.name: manifest[f.name]["sha256"] for f in SUPP_FS + [DART_EXTRA["q3"]]}},
    "quality_gate": GATE, "krx_exception": None if KRX_OK else KRX_EXCEPTION,
    "kospi_peak_daily": [str(daily.idxmax().date()), r(daily.max())], "kospi_last": [str(daily.index[-1].date()), r(daily.iloc[-1])],
    "krx_check": recs(check), "krx_quarter_sum_ok": KRX_OK, "ctrl_ratio": {k: r(v, 3) for k, v in CTRL.items()},
    "fix_counts": FIX["종류"].value_counts().to_dict(), "fix_ttm": {str(k): v for k, v in FIXQ.round(2).to_dict("index").items()},
    "dup_conflicts": CONFLICT, "fig2_compare": COMP2, "fig2_fixed_firms": FIXED,
    "ecos_lag_table": {k: {f"{c[0]}|{c[1]}": v for c, v in row.items()} for k, row in LAGTAB.to_dict("index").items()},
    "screen": recs(screen[["stock_code", "name", "year", "q", "ni_조", "처리"]]),
    "fin_excluded": {"firms": int(fin_out.stock_code.nunique()), "remaining": int(q.stock_code.nunique())},
    "coverage": recs(COV.loc[[p for p in (pd.Period("2016Q1"), pd.Period("2024Q4"), LAST) if p in COV.index]].reset_index(names="period").astype({"period": str}), 1),
    "annual": recs(AY.reset_index(names="year"), 3),
    "fig1": recs(FIG1, 3), "fig2": recs(FIG2, 3), "fig2_path": recs(P, 3),
    "table1": {"A": TA.round(2).to_dict(), "B": TB.round(1).to_dict(), "C": {k: {"E": r(v["이익(조)"]), "PER": r(v.PER), "PER_ctrl_ref": r(v["참고: PER 지배 환산(가정)"])}
                                                                         for k, v in SCN.iterrows()}},
    "table1C_bases": {k: {kk: r(vv) for kk, vv in v.items()} for k, v in SCN4.items()},
    "bridge": {k: {kk: r(vv) for kk, vv in v.items()} for k, v in BR.to_dict("index").items()},
    "mcap_now": r(mc_now, 0), "two_share_ttm": {str(p): r(v, 1) for p, v in CON["두 회사 몫(4분기 합, %)"].items()},
    "heat": peaks.drop(columns="그 달").round(2).to_dict(), "credit_breaks": {str(k): r(v, 1) for k, v in BRK["유가 전월비(%)"].items()},
    "x_main": XMAIN, "end_q": str(END), "last_q": str(LAST),
    "oi_sens": {k: {kk: r(vv, 2) for kk, vv in v.items()} for k, v in OI.to_dict("index").items()},
    "holdco": {"rows": recs(HO.reset_index(names="period").astype({"period": str}), 2), "ex_two_holdco": HOLDX, "overlap_only": OVX, "downturn_two": DOWN2, "n_other_fin_nonfin": len(HOLD_ALL)},
    "listing_filter": {"pre": N_PRE, "post": N_POST}, "fin_mcap": recs(FSC.reset_index(names="period").astype({"period": str}), 2), "fin_mcap_check": FSC_CHECK, "fin_mcap_1030": r(FIN_NOW, 1), "mcap_now_x": r(mc_now_x, 0),
    "ecos_deficit": {"rows": recs(DEFI.reset_index(), 2), "median_abs_err": {k: r(v, 2) for k, v in DEFI_MED.items()}},
    "box_d": BOXD.round(2).reset_index(names="period").astype({"period": str}).to_dict("records"),
    "first_year_annual": FY_OUT, "past_two_contrib": PAST_OUT, "overlap_2025q4": OV25_OUT,
    "two_share_ttm_full": {"series": SH_FULL, "unread": SH_UNREAD, "first_q": str(SH.index[0])},
    "fin_incl_2025q4": FIN_INCL,
}
def _nan_null(o):   # v4.7a: NaN·inf → null(표준 JSON). 결측 의미는 그대로 남긴다
    if isinstance(o, dict): return {k: _nan_null(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [_nan_null(v) for v in o]
    if isinstance(o, float) and not np.isfinite(o): return None
    return o
(OUT / "key_numbers.json").write_text(json.dumps(_nan_null(KEY), ensure_ascii=False, indent=1, allow_nan=False))
for name, df in {"T": T, "Q": Q, "C": C, "A": A, "P": P, "S": SCN, "fix": FIX}.items():
    df.to_csv(OUT / f"t_{name}.csv")
THIS_RUN = ["fig1_decomp_annual.png", "fig1b_first_year.png", "fig2_path_q.png", "fig3_heat.png", "fig4_two_share.png", "key_numbers.json"] + [f"t_{n}.csv" for n in ("T", "Q", "C", "A", "P", "S", "fix")]
print("이번 판 저장:", THIS_RUN, "· 그 밖(옛 판 보관, 인용 안 함):", sorted(p.name for p in OUT.iterdir() if p.name not in THIS_RUN))
