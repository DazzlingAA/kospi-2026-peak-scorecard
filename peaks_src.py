# %% [markdown]
# # 코스피 고점 다섯과 Lamont의 짝 — 새 노트북(새 틀, 2026-12)
#
# v15 노트북(`notebook_src.py` → `econ_kospi.ipynb`)과 그 산출(`out/`)은 건드리지 않는다. 이 노트북의 산출은 모두 `out/peaks/`.
# 정한 값(문턱·가름·본셈·창·고점 날짜·백분위 기준 등)은 코드에 옮겨 적지 않고 과제 폴더 `정한것.md` 「같이 쓰는 계산」에서 읽는다.
#
# 절 차례(고스트덱 일 표): **「성적표」(이 판에 있음)** · **「세 값」(이 판에 있음)** · **「회사별 공시 집계」(이 판에 있음)** · **「2010~2022년 모든 달」(이 판에 있음)** · **「흔들기」(이 판에 있음)** · **「그림 다섯」(이 판에 있음)**.
# 이 판에는 「2010~2022년 모든 달」·「세 값」·「회사별 공시 집계」·「성적표」·「흔들기」 다섯 절과 「그림 다섯」이 있다(「세 값」은 앞 절의 월 계열을, 「회사별 공시 집계」는 「세 값」의 거래소 PER 분모를, 「성적표」는 「세 값」의 고점일 시가총액·시가총액/GDP를, 「흔들기」는 앞 네 절의 값을 써서 파일 뒤에 둠), 맨 뒤에 「그림 다섯」(앞 절 값으로 그림 0~4).

# %%
import os, re, json, hashlib, datetime, warnings
from pathlib import Path
import numpy as np
import pandas as pd

warnings.filterwarnings("ignore", category=FutureWarning)
RAW = Path("data/raw"); OUTP = Path("out/peaks"); OUTP.mkdir(parents=True, exist_ok=True)
PLAN_DIR = Path(os.environ.get("PEAKS_PLAN_DIR", "/Users/jarvis/Library/Mobile Documents/com~apple~CloudDocs/Jarvis/"
                                                  "Projects/econ-data-final-report/새틀-2026-11-28"))
JUNG = PLAN_DIR / "정한것.md"; GHOST = PLAN_DIR / "고스트덱.md"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
print("pandas", pd.__version__, "· numpy", np.__version__)

# ---------- 정한 값: 정한것.md 「같이 쓰는 계산」에서 읽는다 ----------
jt = JUNG.read_text(encoding="utf-8")
sec = jt.split("## 같이 쓰는 계산", 1)[1].split("\n## ", 1)[0]
PARAM_RAW = {}
for ln in sec.splitlines():
    m = re.match(r"^- (.+?) = (.+?) — (.*)$", ln)
    if m: PARAM_RAW[m.group(1).strip()] = (m.group(2).strip(), m.group(3).strip())
NEED = ["문턱", "가름", "본셈", "창", "사후 분해 창", "사후 분해 선", "고점 다섯 날짜", "백분위 기준"]
assert all(k in PARAM_RAW for k in NEED), f"정한것.md 「같이 쓰는 계산」에 빠진 값: {[k for k in NEED if k not in PARAM_RAW]}"
TH = int(PARAM_RAW["문턱"][0]); SPLIT = int(PARAM_RAW["가름"][0]); H = int(PARAM_RAW["창"][0])
W0, W1 = re.fullmatch(r"(\d{4}-\d{2})~(\d{4}-\d{2})", PARAM_RAW["본셈"][0]).groups()
PEAKS = [pd.Timestamp(x) for x in re.findall(r"\d{4}-\d{2}-\d{2}", PARAM_RAW["고점 다섯 날짜"][0])]
assert len(PEAKS) == 5
PCT_BASIS = PARAM_RAW["백분위 기준"][0]
assert PCT_BASIS == "월말", PCT_BASIS
HIST0 = re.search(r"(\d{4}-\d{2})부터", PARAM_RAW["백분위 기준"][1]).group(1)       # 백분위 기록의 첫 달
# 이익/GDP 분모의 공표 시차 — 정한것 「이렇게 가정함」(노트북은 「분기 끝 뒤 석 달째부터」로 센다)
KNUM = {"한": 1, "두": 2, "석": 3, "넉": 4}
gl = [l for l in jt.splitlines() if "노트북은 「분기 끝 뒤" in l]
assert len(gl) == 1, "정한것.md 에 GDP 공표 시차 가정 줄이 하나여야 한다"
GDP_LAG = KNUM[re.search(r"노트북은 「분기 끝 뒤 (\S) 달째부터」", gl[0]).group(1)]
# 고스트덱 「측정·모형」·일 표에서: Newey-West 시차, 경고 구간 잇는 간격, 곁 창의 끝 달
gt = GHOST.read_text(encoding="utf-8")
NW_LAG = int(re.search(r"Newey-West 시차 (\d+)", gt).group(1))
GAP = KNUM[re.search(r"\((\S) 달 안 이어지면 한 구간\)", gt).group(1)]
SIDE_END = re.search(r"곁\((\d{4}-\d{2})까지\)", gt).group(1)
PARAMS = dict(문턱=TH, 가름=SPLIT, 본셈=f"{W0}~{W1}", 창=H, 고점=[str(p.date()) for p in PEAKS], 백분위_기준=PCT_BASIS,
              백분위_기록_시작=HIST0, GDP_공표_시차_개월=GDP_LAG, NW_시차=NW_LAG, 구간_간격_개월=GAP, 곁_끝=SIDE_END,
              정한것_sha256=sha(JUNG), 고스트덱_sha256=sha(GHOST))
print("정한 값(정한것.md 「같이 쓰는 계산」):", {k: PARAM_RAW[k][0] for k in NEED})
print("그 밖에 읽은 값:", dict(백분위_기록_시작=HIST0, GDP_공표_시차_개월=GDP_LAG, NW_시차=NW_LAG, 구간_간격_개월=GAP, 곁_끝=SIDE_END))

# ---------- 원자료: manifest sha 대조 뒤에만 읽는다 ----------
manifest = json.loads((RAW / "manifest.json").read_text())
def raw(rel):
    p = RAW / rel; ent = manifest[Path(rel).name]
    assert ent.get("sha256") == sha(p), f"manifest sha 불일치: {rel}"
    return p
INPUTS = {}

# 산출 묶음: key_numbers.json은 절마다 제 칸만 고친다(다른 절 값은 그대로)
KN_PATH = OUTP / "key_numbers.json"
def kn_update(section, obj):
    kn = json.loads(KN_PATH.read_text()) if KN_PATH.exists() else {}
    kn[section] = obj
    KN_PATH.write_text(json.dumps(kn, ensure_ascii=False, indent=1, default=float))
def rd(v, n=2):
    return None if v is None or (isinstance(v, float) and np.isnan(v)) else round(float(v), n)

# %% [markdown]
# ## 「2010~2022년 모든 달」 — Lamont의 짝
#
# - **그날 보이던 배당수익률**: 한국거래소 [11007] 코스피 일별 배당수익률의 월말 값(%).
# - **그날 보이던 이익/GDP**: 거래소 PER에 든 이익(그 달 말 시가총액 ÷ 그 달 말 거래소 PER) ÷ 그때 나와 있던 네 분기 명목 GDP.
#   「그때 나와 있던」 = 분기 끝 달에서 `GDP_LAG`달 지난 달부터 그 분기를 쓴다(정한것 「이렇게 가정함」).
# - **그때까지 백분위**: 기록 첫 달(`HIST0`)부터 그 달까지의 월말 값 안에서 순위(배당수익률은 낮을수록 높은 백분위).
# - **뒤 24개월 수익률**: 코스피 월말 종가(거래소 파일). 2×2·경고 구간은 단순 %, 회귀는 100·ln.
# - 2×2는 두 값의 그때까지 백분위가 `가름` 이상이면 「높음」(배당수익률은 주가 수준이 높음). 경고는 `문턱` 이상.

# %%
# 거래소 일별 파일(11개) → 일별 → 월말
krx_files = sorted((RAW / "krx").glob("data_*_20261202.csv"))
assert len(krx_files) == 11
k = pd.concat([pd.read_csv(raw(f"krx/{f.name}"), encoding="cp949", dtype=str) for f in krx_files])
for f in krx_files: INPUTS[f"krx/{f.name}"] = sha(f)
k["일자"] = pd.to_datetime(k["일자"].str.replace("/", "-"))
for c in ["종가", "PER", "PBR", "배당수익률"]: k[c] = pd.to_numeric(k[c].str.replace(",", ""), errors="coerce")
bad = (k.PER <= 0) | (k.PBR <= 0) | (k.배당수익률 <= 0)          # 0 값 줄(장중 줄 등)은 뺀다 — manifest zero_rows
zero = k[bad]; k = k[~bad]
k = k.drop_duplicates("일자").set_index("일자").sort_index()
print("거래소 일별:", k.index[0].date(), "~", k.index[-1].date(), len(k), "일 | 뺀 0 값 줄:", sorted(set(zero["일자"].dt.date.astype(str))))
km = k.groupby(k.index.to_period("M")).last()
km_day = k.index.to_series().groupby(k.index.to_period("M")).last()

# ECOS 월 시가총액(천원 → 조 원)
mcp = raw("ecos/kospi_mcap.csv"); INPUTS["ecos/kospi_mcap.csv"] = sha(mcp)
s = pd.read_csv(mcp, dtype={"TIME": str}); mc = pd.Series(s.VALUE.astype(float).values / 1e9, index=pd.PeriodIndex(s.TIME, freq="M"))

# 명목 GDP 분기(십억원 → 조 원), 네 분기 합
gp = raw("ecos/gdp_nominal_q.csv"); INPUTS["ecos/gdp_nominal_q.csv"] = sha(gp)
q = pd.read_csv(gp); q = q[q.TIME.str.contains("Q")]
gq = pd.Series(q.DATA_VALUE.astype(float).values / 1e3, index=pd.PeriodIndex(q.TIME, freq="Q")).sort_index()
g4 = gq.rolling(4).sum()
def gdp_seen(p):
    """그 달 p에 나와 있던 네 분기 명목 GDP — 끝 달 + GDP_LAG ≤ p 인 마지막 분기까지."""
    ok = [qq for qq in g4.dropna().index if qq.asfreq("M", how="end") + GDP_LAG <= p]
    return (g4[ok[-1]], str(ok[-1])) if ok else (np.nan, None)
gdp_m = pd.Series({p: gdp_seen(p)[0] for p in mc.index}); gdp_q_used = pd.Series({p: gdp_seen(p)[1] for p in mc.index})

H0 = pd.Period(HIST0, "M")
DY = km["배당수익률"].loc[H0:]
PER = km["PER"].loc[H0:]
E = (mc / km["PER"].reindex(mc.index)).loc[H0:]          # 거래소 PER에 든 이익(조 원)
EG = (100 * E / gdp_m.reindex(E.index)).dropna()         # 이익/GDP(%)
close = km["종가"]
f24 = 100 * (close.shift(-H) / close - 1)                 # 뒤 24개월 단순 수익률(%)
f24log = 100 * np.log(close.shift(-H) / close)            # 회귀용
W = pd.period_range(W0, W1, freq="M"); WS = pd.period_range(W0, SIDE_END, freq="M")
assert len(W) == 156 and f24.reindex(W).notna().all() and f24.reindex(WS).notna().all()
print("월 자료:", DY.index[0], "~", DY.index[-1], "| 이익/GDP", EG.index[0], "~", EG.index[-1], "| 본셈", W0, "~", W1, len(W), "달 | 곁", W0, "~", SIDE_END, len(WS), "달")

# %%
# 그때까지 백분위(그 달까지의 월말 기록 안에서; 같은 값은 아래로 셈)
def exp_pct(x, low=False):
    x = x.dropna(); v = x.values
    return pd.Series([100 * (np.mean(v[:i + 1] >= v[i]) if low else np.mean(v[:i + 1] <= v[i])) for i in range(len(v))], index=x.index)
pDY = exp_pct(DY, low=True); pEG = exp_pct(EG); pPER = exp_pct(PER)
PCT = {"배당수익률": pDY, "이익/GDP": pEG, "거래소 PER": pPER}

def overlaps(win):
    hi = {nm: {p for p in win if p in s.index and s[p] >= TH} for nm, s in PCT.items()}
    return {"배당수익률·이익/GDP": sorted(map(str, hi["배당수익률"] & hi["이익/GDP"])),
            "거래소 PER·이익/GDP": sorted(map(str, hi["거래소 PER"] & hi["이익/GDP"])),
            "거래소 PER·배당수익률": sorted(map(str, hi["거래소 PER"] & hi["배당수익률"]))}, {nm: len(v) for nm, v in hi.items()}
OV, NWARN = overlaps(W); OV_S, NWARN_S = overlaps(WS)
print(f"겹친 달 수(백분위 {TH} 이상, 본셈 {W0}~{W1}):", {kk: len(v) for kk, v in OV.items()}, "| 값마다 경고 달:", NWARN)
print("   겹친 달:", OV)
print(f"겹친 달 수(곁 {W0}~{SIDE_END}):", {kk: len(v) for kk, v in OV_S.items()}, "| 값마다 경고 달:", NWARN_S)

# %%
# 2×2 — 그때까지 중앙값으로 가름
CELLS = [("둘 다 높음", True, True), ("주가 수준만 높음", True, False), ("이익/GDP만 높음", False, True), ("둘 다 낮음", False, False)]
def two_by_two(win, label):
    rows = []
    for nm, a, b in CELLS:
        c = [p for p in win if (pDY[p] >= SPLIT) == a and (pEG[p] >= SPLIT) == b]
        rows.append(dict(창=label, 칸=nm, 주가수준_높음=a, 이익GDP_높음=b, 달수=len(c), 뒤24개월_평균=rd(f24[c].mean(), 4),
                         뒤24개월_중앙값=rd(f24[c].median(), 2), 첫달=str(c[0]) if c else None, 끝달=str(c[-1]) if c else None))
    t = pd.DataFrame(rows); t["가장_낮음"] = t.뒤24개월_평균 == t.뒤24개월_평균.min(); return t
T22 = pd.concat([two_by_two(W, f"본셈 {W0}~{W1}"), two_by_two(WS, f"곁 {W0}~{SIDE_END}")], ignore_index=True)
assert T22.groupby("창", sort=False).달수.sum().tolist() == [len(W), len(WS)]   # 네 칸이 창의 달을 빠짐없이 나눔
T22.to_csv(OUTP / "t_2x2.csv", index=False)
print(T22[["창", "칸", "달수", "뒤24개월_평균", "뒤24개월_중앙값", "가장_낮음"]].to_string(index=False))

# %%
# 회귀 — 100·ln(P_{t+24}/P_t) = a + b·ln(DY_t) + c·(E/GDP)_t, Newey-West(Bartlett, 시차 NW_LAG, 소표본 보정 없음)
def ols_nw(y, X, L):
    X = np.column_stack([np.ones(len(y)), X]); n = len(y)
    XtXi = np.linalg.inv(X.T @ X); b = XtXi @ X.T @ y; u = y - X @ b
    Z = X * u[:, None]; S = Z.T @ Z
    for l in range(1, L + 1):
        w = 1 - l / (L + 1); G = Z[l:].T @ Z[:-l]; S += w * (G + G.T)
    V = XtXi @ S @ XtXi; se = np.sqrt(np.diag(V))
    return b, se, 1 - (u @ u) / ((y - y.mean()) @ (y - y.mean())), n
REG = pd.DataFrame({"r": f24log, "logDY": np.log(DY), "EGDP": EG, "logPER": np.log(PER)})
MODELS = [(["logDY"], "본"), (["EGDP"], "본"), (["logDY", "EGDP"], "본"), (["logPER"], "곁(머리 아님)"), (["logPER", "EGDP"], "곁(머리 아님)")]
rows = []
for win, wl in ((W, f"본셈 {W0}~{W1}"), (WS, f"곁 {W0}~{SIDE_END}")):
    D = REG.reindex(win).dropna(); assert len(D) == len(win)
    for cols, role in MODELS:
        b, se, r2, n = ols_nw(D.r.values, D[cols].values, NW_LAG)
        for i, c in enumerate(["상수"] + cols):
            rows.append(dict(창=wl, 식=" + ".join(cols), 구분=role, 변수=c, 계수=rd(b[i], 3), 표준오차=rd(se[i], 3), t=rd(b[i] / se[i], 3), R2=rd(r2, 3), 관측=n))
TREG = pd.DataFrame(rows); TREG.to_csv(OUTP / "t_reg.csv", index=False)
REG.reindex(W).assign(달=lambda d: d.index.astype(str)).to_csv(OUTP / "reg_panel.csv", index=False)
print(TREG[TREG.변수 != "상수"].to_string(index=False))
print("상관 logDY·EGDP(본셈):", rd(REG.reindex(W).logDY.corr(REG.reindex(W).EGDP), 3))

# %%
# 경고 구간 — 값마다 그때까지 백분위가 문턱 이상인 달, GAP달 안에 다시 경고면 한 구간.
# 구간 목록은 기록 첫 해(백분위를 열두 달이 안 되는 기록으로 매김)를 빼고 그 다음 해 1월부터.
EP0 = H0 + 12
def episodes(nm, s, win):
    hi = [p for p in s.index if p >= EP0 and s[p] >= TH]; runs = []
    for p in hi:
        if runs and (p - runs[-1][-1]).n <= GAP: runs[-1].append(p)
        else: runs.append([p])
    out = []
    for r_ in runs:
        inw = [p for p in r_ if p in win]
        m0 = inw[0] if inw else None
        e24 = 100 * (E.get(m0 + H, np.nan) / E[m0] - 1) if m0 is not None else np.nan
        out.append(dict(값=nm, 시작=str(r_[0]), 끝=str(r_[-1]), 경고_달=len(r_), 창_안_경고_달=len(inw),
                        창_안_뒤24개월_평균=rd(f24[inw].mean(), 2) if inw else None,
                        창_안_첫_달=str(m0) if m0 is not None else None, 첫_달_뒤24개월_지수=rd(f24[m0], 2) if m0 is not None else None,
                        첫_달부터_24개월_그날_이익=rd(e24, 2), 왼쪽_잘림=bool(inw and r_[0] < win[0]),
                        창=("안" if inw else ("앞" if r_[-1] < win[0] else "뒤"))))
    return out
TEP = pd.DataFrame([row for nm, s in PCT.items() for row in episodes(nm, s, W)])
TEP_S = pd.DataFrame([row for nm, s in PCT.items() for row in episodes(nm, s, WS)])
TEP.insert(0, "본셈", f"{W0}~{W1}"); TEP_S.insert(0, "본셈", f"곁 {W0}~{SIDE_END}")
pd.concat([TEP, TEP_S], ignore_index=True).to_csv(OUTP / "t_episodes.csv", index=False)
print(TEP.drop(columns="본셈").to_string(index=False))
EPSUM = {}
for nm in PCT:
    t = TEP[(TEP.값 == nm) & (TEP.창 == "안")]
    hw = [p for p in W if PCT[nm].get(p, 0) >= TH]; ow = [p for p in W if p in PCT[nm].index and PCT[nm][p] < TH]
    lg = t.loc[t.창_안_경고_달.idxmax()]
    EPSUM[nm] = dict(창_안_경고_달=len(hw), 경고_달_뒤24개월_평균=rd(f24[hw].mean(), 2), 그_밖_달=len(ow), 그_밖_뒤24개월_평균=rd(f24[ow].mean(), 2),
                     가장_긴_구간=f"{lg.시작}~{lg.끝}", 가장_긴_구간_창_안_달=int(lg.창_안_경고_달), 가장_긴_구간_평균=lg.창_안_뒤24개월_평균,
                     첫_달부터_지수와_이익_함께_내림_구간=int(((t.첫_달_뒤24개월_지수 < 0) & (t.첫_달부터_24개월_그날_이익 < 0)).sum()), 창_안_구간=len(t))
    # 제출 직전 감사 4번(12-03): 본셈 전에 이미 켜진 구간(왼쪽 잘림)은 창 안 첫 달이 「경고가 처음 켜진 달」이 아니므로 첫 달 집계에서 뺀 값을 따로 둔다
    tf = t[~t.왼쪽_잘림.astype(bool)]
    EPSUM[nm].update(처음_켜진_구간=len(tf), 처음_켜진_구간_중_함께_내림=int(((tf.첫_달_뒤24개월_지수 < 0) & (tf.첫_달부터_24개월_그날_이익 < 0)).sum()),
                     구간=[dict(시작=r_.시작, 끝=r_.끝, 창_안_달=int(r_.창_안_경고_달), 구간_평균=r_.창_안_뒤24개월_평균, 첫_달=r_.창_안_첫_달,
                               첫_달_뒤24개월_지수=r_.첫_달_뒤24개월_지수, 첫_달부터_24개월_그날_이익=r_.첫_달부터_24개월_그날_이익, 왼쪽_잘림=bool(r_.왼쪽_잘림))
                          for r_ in t.itertuples()])
    print(f"  {nm}: 창 안 경고 달 {len(hw)} → 뒤 24개월 {EPSUM[nm]['경고_달_뒤24개월_평균']}% | 그 밖 {len(ow)} → {EPSUM[nm]['그_밖_뒤24개월_평균']}% | 가장 긴 구간 {EPSUM[nm]['가장_긴_구간']}({EPSUM[nm]['가장_긴_구간_창_안_달']}달) 평균 {EPSUM[nm]['가장_긴_구간_평균']}% | 첫 달부터 지수·이익 함께 내린 구간 {EPSUM[nm]['첫_달부터_지수와_이익_함께_내림_구간']}/{len(t)}")

# %%
# 2026년 6월 — 「둘 다 높음」 칸의 어디에 있나, 본셈 기록 밖인가(그림 4 왼쪽 칸의 점). 고점 뒤 지수.
P26 = pd.Period(str(PEAKS[-1].date())[:7], "M")
x26 = dict(달=str(P26), 배당수익률=rd(DY[P26], 2), 이익GDP=rd(EG[P26], 2), GDP_분기_끝=gdp_q_used[P26],
           배당수익률_백분위=rd(pDY[P26], 1), 이익GDP_백분위=rd(pEG[P26], 1), 거래소PER=rd(PER[P26], 2), 거래소PER_백분위=rd(pPER[P26], 1),
           칸=[nm for nm, a, b in CELLS if (pDY[P26] >= SPLIT) == a and (pEG[P26] >= SPLIT) == b][0],
           본셈_배당수익률_범위=[rd(DY.reindex(W).min(), 2), rd(DY.reindex(W).max(), 2)],
           본셈_이익GDP_범위=[rd(EG.reindex(W).min(), 2), rd(EG.reindex(W).max(), 2)])
x26["배당수익률_기록_밖"] = bool(DY[P26] < DY.reindex(W).min()); x26["이익GDP_기록_밖"] = bool(EG[P26] > EG.reindex(W).max())
pk = PEAKS[-1]; after = k.종가.loc[pk:]
x26.update(고점일=str(pk.date()), 고점_종가=rd(k.종가[pk], 2), 고점_뒤_최저일=str(after.idxmin().date()), 고점_뒤_최저=rd(after.min(), 2),
           고점_뒤_최저까지_내림=rd(100 * (after.min() / k.종가[pk] - 1), 1), 고점_뒤_최저까지_달=rd((after.idxmin() - pk).days / 30.4375, 1),
           자료_끝=str(k.index[-1].date()))
print("2026년 6월:", x26)

# %%
# 주장 10~13 버리는 결과 판정(고스트덱 주장 칸)
B = REG.reindex(W); row = lambda f, v: TREG[(TREG.창 == f"본셈 {W0}~{W1}") & (TREG.식 == f) & (TREG.변수 == v)].iloc[0]
j = TREG[TREG.창 == f"본셈 {W0}~{W1}"]
low_cell = T22[(T22.창 == f"본셈 {W0}~{W1}") & T22.가장_낮음].칸.tolist()
dy_signs = [row("logDY", "logDY").계수, row("logDY + EGDP", "logDY").계수]
eg_t = row("logDY + EGDP", "EGDP").t
per_long = EPSUM["거래소 PER"]["가장_긴_구간_평균"]; eg_long = EPSUM["이익/GDP"]["가장_긴_구간_평균"]
JUDGE = {
 "10": ("나옴" if OV["배당수익률·이익/GDP"] else "안 나옴",
        f"배당수익률·이익/GDP 같은 달 경고 {len(OV['배당수익률·이익/GDP'])}달 (거래소 PER·이익/GDP {len(OV['거래소 PER·이익/GDP'])}, 거래소 PER·배당수익률 {len(OV['거래소 PER·배당수익률'])})"),
 "11": ("안 나옴" if low_cell == ["둘 다 높음"] else "나옴", f"네 칸 가운데 가장 낮은 칸: {low_cell}"),
 "12": ("안 나옴" if all(v > 0 for v in dy_signs) and abs(eg_t) <= 2 else "나옴",
        f"로그 배당수익률 계수 혼자 {dy_signs[0]:+.2f}·함께 {dy_signs[1]:+.2f}(부호 +, 탐색과 같은 쪽이면 안 나옴) | 함께 넣은 식 이익/GDP t {eg_t:+.2f}(|t|>2면 나옴)"),
 "13": ("나옴" if per_long is not None and per_long > 0 else "안 나옴",
        f"가장 긴 구간 평균: 거래소 PER {EPSUM['거래소 PER']['가장_긴_구간']} {per_long}% · 이익/GDP {EPSUM['이익/GDP']['가장_긴_구간']} {eg_long}% "
        f"(잣대: 고스트덱 예 「PER 가장 긴 구간이 양수」면 나옴) | 첫 달부터 지수·이익 함께 내림: 이익/GDP {EPSUM['이익/GDP']['첫_달부터_지수와_이익_함께_내림_구간']}/{EPSUM['이익/GDP']['창_안_구간']}, "
        f"거래소 PER {EPSUM['거래소 PER']['첫_달부터_지수와_이익_함께_내림_구간']}/{EPSUM['거래소 PER']['창_안_구간']}, 배당수익률 {EPSUM['배당수익률']['첫_달부터_지수와_이익_함께_내림_구간']}/{EPSUM['배당수익률']['창_안_구간']}"),
}
for c, (v, why) in JUDGE.items(): print(f"주장 {c} 버리는 결과: {v} — {why}")

# %%
# key_numbers.json — 이 절의 칸 「lamont」
T22m = T22[T22.창 == f"본셈 {W0}~{W1}"].set_index("칸"); T22s = T22[T22.창 == f"곁 {W0}~{SIDE_END}"].set_index("칸")
regd = lambda wl: {f: {r_.변수: dict(계수=r_.계수, t=r_.t) for r_ in TREG[(TREG.창 == wl) & (TREG.식 == f)].itertuples() if r_.변수 != "상수"} | {"R2": TREG[(TREG.창 == wl) & (TREG.식 == f)].R2.iloc[0]}
                   for f in TREG[TREG.창 == wl].식.unique()}
kn_update("lamont", dict(
    params=PARAMS, inputs_sha256=INPUTS, src_sha256=sha("peaks_src.py") if Path("peaks_src.py").exists() else None,
    본셈_달=len(W), 곁_달=len(WS),
    겹친_달_수={kk: len(v) for kk, v in OV.items()}, 겹친_달=OV, 겹친_달_수_곁={kk: len(v) for kk, v in OV_S.items()}, 경고_달_수=NWARN,
    t2x2={c: dict(달수=int(T22m.loc[c, "달수"]), 뒤24개월_평균=T22m.loc[c, "뒤24개월_평균"]) for c in T22m.index},
    t2x2_곁={c: dict(달수=int(T22s.loc[c, "달수"]), 뒤24개월_평균=T22s.loc[c, "뒤24개월_평균"]) for c in T22s.index},
    회귀=regd(f"본셈 {W0}~{W1}"), 회귀_곁=regd(f"곁 {W0}~{SIDE_END}"),
    상관_logDY_EGDP=rd(B.logDY.corr(B.EGDP), 3),
    경고_구간_요약=EPSUM, x2026_06=x26, 판정={c: dict(결과=v, 근거=why) for c, (v, why) in JUDGE.items()},
    written_utc=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")))
print("저장:", KN_PATH, "· t_2x2.csv · t_reg.csv · t_episodes.csv · reg_panel.csv")

# %% [markdown]
# ### 대조 — 탐색값(`a17`·`a19`·`a20`)과 일 「결론 셈 먼저 다른 길로」(`saeteul-recheck`)
# 그 파일들이 있는 곳(만든 사람의 컴퓨터)에서만 돈다. 없으면 건너뛴다. 산출 `out/peaks/diff_lamont.csv`.

# %%
SCR = Path(os.environ.get("PEAKS_SCRATCH", "/Users/jarvis/py-work/econ-final/scratch"))
EX4, RCK = SCR / "saeteul-explore-4", SCR / "saeteul-recheck"
if all((EX4 / f).exists() for f in ("a17.log", "a19.log", "a20.log")) and (RCK / "recheck.log").exists():
    DIF = []
    def add(item, mine, src, ref, tol):
        if isinstance(ref, str) or mine is None or ref is None:
            d = None; same = mine is not None and ref is not None and str(mine) == str(ref)
        else:
            d = round(float(mine) - float(ref), 6); same = abs(d) <= tol
        DIF.append(dict(항목=item, 이_노트북=mine, 대조=src, 대조_값=ref, 차이=d, 같음=same))
    NM19 = {"PER": "거래소 PER", "배당수익률(낮을수록)": "배당수익률", "이익/GDP": "이익/GDP"}
    # a19 — 경고 구간·겹침·2×2
    cur = None; L19 = (EX4 / "a19.log").read_text().splitlines()
    for ln in L19:
        m = re.match(r"== (.+?): 2006-01~2026-06 경고 구간", ln)
        if m: cur = NM19[m.group(1)]; continue
        m = re.match(r"\s+(\d{4}-\d{2})~(\d{4}-\d{2}) 경고 달 (\d+)(.*)", ln)
        if m and cur:
            a, b, n, rest = m.groups(); t = TEP[(TEP.값 == cur) & (TEP.시작 == a)]
            if t.empty: add(f"a19 경고 구간 {cur} {a}~{b}", None, "a19.log", f"{a}~{b}", 0); continue
            t = t.iloc[0]; add(f"a19 경고 구간 {cur} {a} 끝 달", t.끝, "a19.log", b, 0); add(f"a19 경고 구간 {cur} {a} 경고 달", t.경고_달, "a19.log", int(n), 0)
            m2 = re.search(r"창 안 (\d+)달 평균 뒤24 ([-\d.]+)% \| 창 안 첫 달 (\S+) 뒤24 ([-\d.na]+)%", rest)
            if m2 and m2.group(3) != "-":
                add(f"a19 경고 구간 {cur} {a} 창 안 달", t.창_안_경고_달, "a19.log", int(m2.group(1)), 0)
                add(f"a19 경고 구간 {cur} {a} 창 안 평균 뒤24(%)", t.창_안_뒤24개월_평균, "a19.log", float(m2.group(2)), 0.05)
                add(f"a19 경고 구간 {cur} {a} 첫 달 뒤24(%)", t.첫_달_뒤24개월_지수, "a19.log", float(m2.group(4)), 0.05)
            continue
        m = re.match(r"\s+창 안 경고 달 (\d+) 평균 ([-\d.]+)% \| 그 밖 (\d+) ([-\d.]+)%", ln)
        if m and cur:
            e = EPSUM[cur]; add(f"a19 {cur} 창 안 경고 달", e["창_안_경고_달"], "a19.log", int(m.group(1)), 0)
            add(f"a19 {cur} 경고 달 뒤24 평균(%)", e["경고_달_뒤24개월_평균"], "a19.log", float(m.group(2)), 0.05)
            add(f"a19 {cur} 그 밖 뒤24 평균(%)", e["그_밖_뒤24개월_평균"], "a19.log", float(m.group(4)), 0.05)
        m = re.match(r"같은 달 겹침\(창 안\): 배당수익률&이익/GDP (\d+) \| PER&이익/GDP (\d+) \| PER&배당수익률 (\d+)", ln)
        if m:
            for key, v in zip(["배당수익률·이익/GDP", "거래소 PER·이익/GDP", "거래소 PER·배당수익률"], m.groups()): add(f"a19 겹친 달 {key}", len(OV[key]), "a19.log", int(v), 0)
        m = re.match(r"\s+주가 수준 (높음|낮음) · 이익/GDP (높음|낮음): ([-\d.]+)% \((\d+)\)", ln)
        if m:
            c = [nm for nm, a_, b_ in CELLS if a_ == (m.group(1) == "높음") and b_ == (m.group(2) == "높음")][0]
            add(f"a19 2×2 {c} 평균(%)", T22m.loc[c, "뒤24개월_평균"], "a19.log", float(m.group(3)), 0.05); add(f"a19 2×2 {c} 달 수", int(T22m.loc[c, "달수"]), "a19.log", int(m.group(4)), 0)
        m = re.match(r"2026-06 백분위: .*'PER': np.float64\(([\d.]+)\), '배당수익률\(낮을수록\)': np.float64\(([\d.]+)\), '이익/GDP': np.float64\(([\d.]+)\)", ln)
        if m:
            add("a19 2026-06 거래소 PER 백분위", x26["거래소PER_백분위"], "a19.log", float(m.group(1)), 0.05)
            add("a19 2026-06 배당수익률 백분위", x26["배당수익률_백분위"], "a19.log", float(m.group(2)), 0.05)
            add("a19 2026-06 이익/GDP 백분위", x26["이익GDP_백분위"], "a19.log", float(m.group(3)), 0.05)
    # a17 — 창 안 경고 구간의 첫 달부터 지수·그날 이익(본셈·곁)
    blk = None
    for ln in (EX4 / "a17.log").read_text().splitlines():
        m = re.match(r"== 시작 달 (\S+)~(\S+)", ln)
        if m: blk = m.group(2); continue
        m = re.match(r"\s+(거래소 PER|이익/GDP\(그날\)): 경고 달 (\d+) → 뒤 24개월 ([-\d.]+)% \| 그 밖 (\d+) → ([-\d.]+)%", ln)
        if m:
            cur = "거래소 PER" if m.group(1) == "거래소 PER" else "이익/GDP"
            win = W if blk == W1 else WS; tag = "본셈" if blk == W1 else "곁"
            hw = [p for p in win if PCT[cur].get(p, 0) >= TH]
            add(f"a17 {tag} {cur} 경고 달", len(hw), "a17.log", int(m.group(2)), 0); add(f"a17 {tag} {cur} 경고 달 뒤24(%)", rd(f24[hw].mean(), 2), "a17.log", float(m.group(3)), 0.05)
            continue
        m = re.match(r"\s+(\d{4}-\d{2})~(\d{4}-\d{2}) 경고 달 (\d+), 그 달들 뒤 24개월 평균 ([-\d.]+)% \| 첫 달부터 24개월: 지수 ([-\d.]+)%, 그날 이익 ([-\d.]+)%", ln)
        if m:
            tb = TEP if blk == W1 else TEP_S; tag = "본셈" if blk == W1 else "곁"
            t = tb[(tb.값 == cur) & (tb.창_안_첫_달 == m.group(1))]
            if t.empty: add(f"a17 {tag} {cur} 구간 첫 달 {m.group(1)}", None, "a17.log", f"{m.group(1)}~{m.group(2)}", 0); continue
            t = t.iloc[0]
            add(f"a17 {tag} {cur} {m.group(1)} 창 안 달", t.창_안_경고_달, "a17.log", int(m.group(3)), 0)
            add(f"a17 {tag} {cur} {m.group(1)} 첫 달부터 지수(%)", t.첫_달_뒤24개월_지수, "a17.log", float(m.group(5)), 0.05)
            add(f"a17 {tag} {cur} {m.group(1)} 첫 달부터 그날 이익(%)", t.첫_달부터_24개월_그날_이익, "a17.log", float(m.group(6)), 0.05)
    # a20 — 회귀
    for ln in (EX4 / "a20.log").read_text().splitlines():
        m = re.match(r"^(logDY|EGDP|logPER)( \+ EGDP)?\s+(.*) R2 ([\d.]+)$", ln)
        if m:
            f = m.group(1) + (m.group(2) or "")
            for v, b_, t_ in re.findall(r"(\w+) ([+-][\d.]+)\(t ([+-][\d.]+)\)", m.group(3)):
                rr = TREG[(TREG.창 == f"본셈 {W0}~{W1}") & (TREG.식 == f) & (TREG.변수 == v)].iloc[0]
                add(f"a20 회귀 {f} · {v} 계수", rr.계수, "a20.log", float(b_), 0.005); add(f"a20 회귀 {f} · {v} t", rr.t, "a20.log", float(t_), 0.005)
            add(f"a20 회귀 {f} R2", TREG[(TREG.창 == f"본셈 {W0}~{W1}") & (TREG.식 == f)].R2.iloc[0], "a20.log", float(m.group(4)), 0.0005)
        m = re.match(r"상관 logDY·EGDP ([-\d.]+)", ln)
        if m: add("a20 상관 logDY·EGDP", rd(B.logDY.corr(B.EGDP), 3), "a20.log", float(m.group(1)), 0.0005)
        m = re.match(r"2026-06 값 \{'logDY': ([-\d.]+), 'EGDP': ([-\d.]+).*창 안 범위 logDY ([-\d.]+) ([-\d.]+) EGDP ([-\d.]+) ([-\d.]+)", ln)
        if m:
            add("a20 2026-06 logDY", rd(np.log(DY[P26]), 3), "a20.log", float(m.group(1)), 0.0005); add("a20 2026-06 이익/GDP(%)", rd(EG[P26], 3), "a20.log", float(m.group(2)), 0.0005)
            add("a20 본셈 logDY 최소", rd(B.logDY.min(), 2), "a20.log", float(m.group(3)), 0.005); add("a20 본셈 logDY 최대", rd(B.logDY.max(), 2), "a20.log", float(m.group(4)), 0.005)
            add("a20 본셈 이익/GDP 최소", rd(B.EGDP.min(), 2), "a20.log", float(m.group(5)), 0.005); add("a20 본셈 이익/GDP 최대", rd(B.EGDP.max(), 2), "a20.log", float(m.group(6)), 0.005)
    # 결론 셈 먼저 다른 길로 — 2×2(직전 분기 정의 · GDP 늦춘 정의), 회귀(statsmodels HAC), 회귀 자료
    for ln in (RCK / "recheck.log").read_text().splitlines():
        m = re.match(r"\s+\[(그때까지 중앙값\(본셈, 새 코드\)|GDP 늦춘 정의 · 그때까지 중앙값)\] (.*)  →", ln)
        if m:
            tag = "직전 분기 정의" if m.group(1).startswith("그때까지") else "GDP 늦춘 정의"
            for a_, b_, v, n in re.findall(r"주가 수준 (높음|낮음) · 이익/GDP (높음|낮음): ([-\d.]+)% \((\d+)\)", m.group(2)):
                c = [nm for nm, x_, y_ in CELLS if x_ == (a_ == "높음") and y_ == (b_ == "높음")][0]
                add(f"recheck 2×2({tag}) {c} 평균(%)", T22m.loc[c, "뒤24개월_평균"], "recheck.log", float(v), 0.05); add(f"recheck 2×2({tag}) {c} 달 수", int(T22m.loc[c, "달수"]), "recheck.log", int(n), 0)
    for fn, tag in (("reg_out_reg_panel.json", "직전 분기 정의"), ("reg_out_reg_panel_gdplag.json", "GDP 늦춘 정의")):
        if (RCK / fn).exists():
            for f, dd in json.loads((RCK / fn).read_text()).items():
                for v, (b_, t_) in dd["보정 없음"].items():
                    rr = TREG[(TREG.창 == f"본셈 {W0}~{W1}") & (TREG.식 == f) & (TREG.변수 == v)].iloc[0]
                    add(f"recheck 회귀({tag}, statsmodels) {f} · {v} 계수", rr.계수, fn, b_, 0.005); add(f"recheck 회귀({tag}, statsmodels) {f} · {v} t", rr.t, fn, t_, 0.005)
    if (RCK / "reg_panel_gdplag.csv").exists():
        rp = pd.read_csv(RCK / "reg_panel_gdplag.csv", index_col=0); rp.index = pd.PeriodIndex(rp.index, freq="M"); mine = REG.reindex(W)
        for c in ("r", "logDY", "EGDP"): add(f"recheck 회귀 자료(GDP 늦춘 정의) {c} 156달 최대 |차이|", rd((mine[c] - rp[c]).abs().max(), 6), "reg_panel_gdplag.csv", 0.0, 1e-6)
    DIFT = pd.DataFrame(DIF); DIFT.to_csv(OUTP / "diff_lamont.csv", index=False)
    print(f"대조 {len(DIFT)}개 · 같음 {int(DIFT.같음.sum())} · 다름 {int((~DIFT.같음).sum())}")
    print(DIFT[~DIFT.같음].to_string(index=False))
else:
    print("탐색·대조 파일이 없어 대조를 건너뜀")

# %% [markdown]
# ## 「세 값」 — 고점 다섯의 배당수익률·이익/GDP·거래소 PER, 항등식, PER 분모 이익 계단, 사후 분해
#
# - **고점일 값**: 한국거래소 [11007] 코스피 일별 파일의 그날 배당수익률(%)·PER(배).
# - **고점일 시가총액**: 그 달에 보이던 나눗수(전 달 말 ECOS 시가총액 ÷ 전 달 말 거래소 종가) × 그날 종가(조 원).
# - **그날 이익** = 고점일 시가총액 ÷ 그날 거래소 PER(거래소 PER 분모에 든 이익). **이익/GDP** = 그날 이익 ÷ 그때 나와 있던 네 분기 명목 GDP(앞 절과 같은 `GDP_LAG`).
# - **백분위(본셈, 월말 기준)**: 기록 첫 달(`HIST0`)부터 고점 **전 달** 말까지의 월말 값 + 고점일 값 하나(배당수익률은 낮을수록 높은 백분위).
#   일별 기준(기록 첫날부터 고점일까지의 일별 값)은 곁 — 흔들어 본 표와 주장 7 판정(「그날까지 백분위」)에 쓴다.
# - **항등식** 시가총액/GDP = PER × 이익/GDP 를 두 벌로: 그날 값(거래소 PER·그날 이익·그때 나와 있던 GDP)과 사후 값(그 날이 든 기간의 이익 — 뒤에 공시돼 거래소 PER 분모에 들어간 값 — 과 같은 기간 네 분기 GDP).
# - **사후 이익을 읽는 달**(탐색 `a3_sync.py`와 같은 매핑, 거래소 공식 문서는 못 찾음 — 아래 「계단」 표로 자료에서 확인):
#   2016년 사업연도까지 사업연도 Y 이익 = Y+1년 6월 그날 이익(2016년은 2017년 5월), 2017년부터 분기 네 분기 이익 = 1분기 → 6월, 2분기 → 9월, 3분기 → 12월, 4분기 → 이듬해 5월.
#   달 p의 사후 이익은 2017-01부터 p가 든 분기의 네 분기 이익, 그 전은 p가 든 사업연도 이익.
# - **사후 분해**: Δln 시가총액 = Δln 사후 이익 + Δln 사후 PER. 끝 = 고점일, 시작 = 고점일에서 달력 N개월 앞(그날 또는 앞 마지막 거래일). 이익 몫 = Δln 이익 ÷ Δln 시가총액.

# %%
DEC_MAIN = int(PARAM_RAW["사후 분해 창"][0]); DEC_LINE = float(PARAM_RAW["사후 분해 선"][0])
_m = re.search(r"사후 분해\((\d+)·(\d+)개월\)", gt)            # 고스트덱 일 표 「세 값」 줄: 사후 분해(18·24개월)
DEC_WINS = sorted({int(_m.group(1)), int(_m.group(2))}); assert DEC_MAIN in DEC_WINS
STEP_PCT = 5.0      # 그날 이익이 전 달(전날) 대비 이만큼(%) 넘게 바뀌면 「계단」으로 표시 — 이 절에서 정한 표시 기준(판정 문턱 아님)
PARAMS3 = dict(사후_분해_창=DEC_MAIN, 사후_분해_창_곁=[w for w in DEC_WINS if w != DEC_MAIN], 사후_분해_선=DEC_LINE, 문턱=TH,
               GDP_공표_시차_개월=GDP_LAG, 백분위_기록_시작=HIST0, 계단_표시_기준_퍼센트=STEP_PCT, 고점=[str(p.date()) for p in PEAKS])
print("세 값 — 정한 값:", PARAMS3)

# 날마다 시가총액·그날 이익·이익/GDP·시가총액/GDP
div_prev = (mc / km["종가"].reindex(mc.index)).shift(1)          # 달 p에 쓰는 나눗수 = p-1 달 말 시가총액 ÷ 종가
dmon = k.index.to_period("M")
mc_d = pd.Series(k.종가.values * div_prev.reindex(dmon).values, index=k.index).dropna()
GDP_MON = {p: gdp_seen(p) for p in sorted(set(dmon))}
gdp_d = pd.Series([GDP_MON[p][0] for p in mc_d.index.to_period("M")], index=mc_d.index)
E_d = mc_d / k.PER.reindex(mc_d.index)
EG_d = 100 * E_d / gdp_d
MCG_d = 100 * mc_d / gdp_d
MCG = (100 * mc / gdp_m.reindex(mc.index)).loc[H0:].dropna()     # 월말 시가총액/GDP
print("날마다 시가총액:", mc_d.index[0].date(), "~", mc_d.index[-1].date(), len(mc_d), "일")

# %%
# 고점 다섯 — 세 값(+ 항등식 왼쪽 시가총액/GDP), 백분위 두 기준
def pct_of(h, v, low=False):
    h = np.asarray(h, float); h = h[~np.isnan(h)]
    return 100 * (np.mean(h >= v) if low else np.mean(h <= v))
def pct_month(sm, v, d, low=False):      # 기록 첫 달 ~ 고점 전 달 말 월말 값 + 고점일 값
    h = sm.loc[H0: d.to_period("M") - 1].dropna().values
    return pct_of(np.append(h, v), v, low)
def pct_day(sd, d, low=False):           # 기록 첫날 ~ 고점일 일별 값
    h = sd.loc[:d].dropna(); assert h.index[-1] == d
    return pct_of(h.values, h.iloc[-1], low)
VALS = {"배당수익률": (DY, k.배당수익률, True), "이익/GDP": (EG, EG_d, False), "거래소 PER": (PER, k.PER, False), "시가총액/GDP": (MCG, MCG_d, False)}
rows3 = []; PKV = {}
for pk in PEAKS:
    assert pk in k.index and pk in mc_d.index, pk
    tag = str(pk.year); P = pk.to_period("M")
    r = dict(고점=tag, 날=str(pk.date()), 종가=rd(k.종가[pk], 2), 고점일_시가총액_조=rd(mc_d[pk], 1), 그날_이익_조=rd(E_d[pk], 1),
             GDP_네분기_조=rd(gdp_d[pk], 1), GDP_분기_끝=GDP_MON[P][1])
    for nm, (sm, sd, low) in VALS.items():
        v = float(sd[pk]); r[f"{nm}"] = rd(v, 2)
        r[f"{nm}_백분위_월말"] = rd(pct_month(sm, v, pk, low), 1); r[f"{nm}_백분위_일별"] = rd(pct_day(sd, pk, low), 1)
    rows3.append(r); PKV[tag] = r
T3 = pd.DataFrame(rows3); T3.to_csv(OUTP / "t_three.csv", index=False)
print(T3.set_index("고점").T.to_string())

# %%
# 항등식 — 시가총액/GDP = PER × 이익/GDP, 그날 값과 사후 값
Em = E.copy()                                                     # 앞 절: 월말 시가총액 ÷ 월말 거래소 PER(조 원)
FY, TT = {}, {}
for y in range(Em.index[0].year - 1, Em.index[-1].year):
    m = pd.Period(f"{y + 1}-05" if y >= 2016 else f"{y + 1}-06", "M")
    if m in Em.index and not np.isnan(Em[m]): FY[y] = (float(Em[m]), str(m))
for y in range(2016, Em.index[-1].year + 1):
    for qn, (mm, dy) in {1: ("06", 0), 2: ("09", 0), 3: ("12", 0), 4: ("05", 1)}.items():
        m = pd.Period(f"{y + dy}-{mm}", "M")
        if m in Em.index and not np.isnan(Em[m]): TT[pd.Period(f"{y}Q{qn}", "Q")] = (float(Em[m]), str(m))
QREG0 = pd.Period("2017-01", "M")
def post(p):
    """달 p의 사후 이익(그 달이 든 기간), 그 기간 이름, 읽은 달, 같은 기간 네 분기 GDP, GDP 분기 끝."""
    if p >= QREG0:
        q = p.asfreq("Q"); e, src = TT.get(q, (np.nan, None)); gq_ = q; lab = f"{q} 네 분기"
    else:
        e, src = FY.get(p.year, (np.nan, None)); gq_ = pd.Period(f"{p.year}Q4", "Q"); lab = f"{p.year} 사업연도"
    return e, lab, src, float(g4.get(gq_, np.nan)), str(gq_)
irows = []
for pk in PEAKS:
    tag = str(pk.year); P = pk.to_period("M"); cap = float(mc_d[pk])
    e_post, lab, src, g_post, gq_post = post(P)
    for kind, per_, e_, g_, elab, glab in (("그날 값", float(k.PER[pk]), float(E_d[pk]), float(gdp_d[pk]), "거래소 PER 분모(그날)", GDP_MON[P][1]),
                                           ("사후 값", cap / e_post, e_post, g_post, f"{lab}(읽은 달 {src})", gq_post)):
        eg_ = 100 * e_ / g_; mcg_ = 100 * cap / g_
        irows.append(dict(고점=tag, 날=str(pk.date()), 벌=kind, 고점일_시가총액_조=cap, 이익_조=e_, 이익_기간=elab, GDP_조=g_, GDP_분기_끝=glab,
                          PER=per_, 이익GDP=eg_, 시가총액GDP=mcg_, PER_곱_이익GDP=per_ * eg_, 잔차=mcg_ - per_ * eg_))
TID = pd.DataFrame(irows); TID.to_csv(OUTP / "t_identity.csv", index=False)
ID_RESID = float(TID.잔차.abs().max())
print(TID.drop(columns=["날"]).round(3).to_string(index=False))
print("항등식 잔차 최대 |시가총액/GDP − PER × 이익/GDP|:", ID_RESID)

# %%
# 거래소 PER 분모 이익의 계단(공시 시차) — 월말 그날 이익과 사후 이익
den = pd.DataFrame({"거래소PER": PER.reindex(Em.index), "시가총액_조": mc.reindex(Em.index), "그날_이익_조": Em})
den["전달_대비_퍼센트"] = 100 * (den.그날_이익_조 / den.그날_이익_조.shift(1) - 1)
den["계단"] = den.전달_대비_퍼센트.abs() >= STEP_PCT
pp = [post(p) for p in den.index]
den["사후_이익_조"] = [x[0] for x in pp]; den["사후_기간"] = [x[1] for x in pp]; den["사후_읽은_달"] = [x[2] for x in pp]
den["그날_나누기_사후"] = den.그날_이익_조 / den.사후_이익_조
den = den.dropna(subset=["그날_이익_조"])
den.assign(달=den.index.astype(str)).to_csv(OUTP / "t_per_denominator.csv", index=False)
stp = den[den.계단]
MAPM = {"~2016": [4, 5, 6], "2017~": [5, 6, 9, 12]}               # 매핑이 기대하는 계단 달(사업연도 끝 뒤 4~6월, 분기 매핑 달)
off = [str(p) for p in stp.index if p.month not in (MAPM["2017~"] if p >= QREG0 else MAPM["~2016"])]
print(f"계단(그날 이익 전 달 대비 |Δ| ≥ {STEP_PCT}%) {len(stp)}달 — 매핑 달 밖:", off)
print("   ", {str(p): rd(v, 1) for p, v in stp.전달_대비_퍼센트.items()})
# 날마다: 같은 달 안에서 전날 대비 그날 이익이 바뀐 날(달 안에서는 나눗수가 같아 거래소 PER 분모가 바뀐 날만 걸림)
ed = pd.DataFrame({"E": E_d, "m": E_d.index.to_period("M")}); ed["prev_m"] = ed.m.shift(1); ed["chg"] = 100 * (ed.E / ed.E.shift(1) - 1)
dstep = ed[(ed.m == ed.prev_m) & (ed.chg.abs() >= STEP_PCT)]
dstep.assign(날=dstep.index.date.astype(str))[["날", "E", "chg"]].rename(columns={"E": "그날_이익_조", "chg": "전날_대비_퍼센트"}).to_csv(OUTP / "t_per_steps_daily.csv", index=False)
print("날마다 계단(2024~):", {str(d.date()): (rd(r_.E, 1), rd(r_.chg, 1)) for d, r_ in dstep.loc["2024":].iterrows()})
# 주장 8 숫자: 고점 달 분모 → 고점 뒤 첫 계단 분모, 같은 주가로 PER
P26 = PEAKS[-1].to_period("M"); pk26 = PEAKS[-1]
aft = den.loc[P26 + 1:]; first_step = aft[aft.계단].index[0] if aft.계단.any() else None
q_exp = P26.asfreq("Q"); exp_m = TT.get(q_exp, (np.nan, None))[1]           # 매핑대로면 고점 분기 네 분기 이익을 읽는 달
den_step = dict(고점_달=str(P26), 고점_달_그날_이익_조=rd(Em[P26], 2), 고점_달_말_PER=rd(PER[P26], 2),
                고점_뒤_첫_계단_달=str(first_step) if first_step is not None else None,
                매핑이_기대한_달=exp_m,
                첫_계단_뒤_이익_조=rd(Em[first_step], 2) if first_step is not None else None,
                같은_주가_고점_달_말_PER=rd(mc[P26] / Em[first_step], 2) if first_step is not None else None,
                고점일_PER=rd(k.PER[pk26], 2), 같은_주가_고점일_PER=rd(mc_d[pk26] / Em[first_step], 2) if first_step is not None else None,
                사이_달_그날_이익={str(p): rd(Em[p], 1) for p in den.loc[P26:first_step].index} if first_step is not None else None,
                고점_뒤_첫_날마다_계단=str(dstep.loc[pk26:].index[0].date()) if len(dstep.loc[pk26:]) else None,
                계단_매핑_밖_달=off, 계단_달_수=int(len(stp)))
print("PER 분모 계단(주장 8):", den_step)

# %%
# 사후 분해 — 고점 앞 N개월 상승을 사후 이익과 사후 PER로
def on_or_before(t):
    return k.index[k.index.searchsorted(t, side="right") - 1]
drows = []
for pk in PEAKS:
    for w in DEC_WINS:
        s = on_or_before(pk - pd.DateOffset(months=w))
        e0, l0, s0, *_ = post(s.to_period("M")); e1, l1, s1, *_ = post(pk.to_period("M"))
        m0, m1 = float(mc_d[s]), float(mc_d[pk]); dm = np.log(m1 / m0); de = np.log(e1 / e0)
        drows.append(dict(고점=str(pk.year), 창=w, 구분="본" if w == DEC_MAIN else "곁", 시작일=str(s.date()), 끝일=str(pk.date()),
                          시작_시가총액_조=m0, 끝_시가총액_조=m1, 시가총액_배=m1 / m0, 시작_이익_조=e0, 시작_이익_기간=l0, 끝_이익_조=e1, 끝_이익_기간=l1,
                          이익_배=e1 / e0, 시작_사후PER=m0 / e0, 끝_사후PER=m1 / e1, dln_시가총액=dm, dln_이익=de, dln_PER=dm - de,
                          이익_몫_퍼센트=100 * de / dm, 끌어올린_쪽="이익" if 100 * de / dm >= DEC_LINE else "PER"))
TDEC = pd.DataFrame(drows); TDEC.to_csv(OUTP / "t_decomp.csv", index=False)
assert (TDEC.dln_시가총액 - TDEC.dln_이익 - TDEC.dln_PER).abs().max() < 1e-12
print(TDEC[["고점", "창", "구분", "시작일", "시가총액_배", "이익_배", "시작_사후PER", "끝_사후PER", "이익_몫_퍼센트", "끌어올린_쪽"]].round(2).to_string(index=False))

# %%
# 주장 6~9 버리는 결과 판정(고스트덱 주장 칸)
v26 = PKV[str(PEAKS[-1].year)]; others = [t for t in PKV if t != str(PEAKS[-1].year)]
both = {b: [t for t in others if PKV[t][f"배당수익률_백분위_{b}"] >= TH and PKV[t][f"이익/GDP_백분위_{b}"] >= TH] for b in ("월말", "일별")}
low26 = {b: [nm for nm in ("배당수익률", "이익/GDP") if v26[f"{nm}_백분위_{b}"] < TH] for b in ("월말", "일별")}
dec26 = TDEC[(TDEC.고점 == str(PEAKS[-1].year)) & (TDEC.창 == DEC_MAIN)].iloc[0]
JUDGE3 = {
 "6": ("나옴" if any(low26.values()) or any(both.values()) else "안 나옴",
       f"2026 배당수익률 백분위 월말 {v26['배당수익률_백분위_월말']}·일별 {v26['배당수익률_백분위_일별']}, 이익/GDP 월말 {v26['이익/GDP_백분위_월말']}·일별 {v26['이익/GDP_백분위_일별']} "
       f"(문턱 {TH} 아래: {low26}) | 다른 고점에서 둘 다 경고: {both} | "
       + " · ".join(f"{t} 배당 {PKV[t]['배당수익률_백분위_월말']}/{PKV[t]['배당수익률_백분위_일별']} 이익 {PKV[t]['이익/GDP_백분위_월말']}/{PKV[t]['이익/GDP_백분위_일별']}" for t in others) + " (월말/일별)"),
 "7": ("나옴" if v26["거래소 PER_백분위_일별"] < TH else "안 나옴",
       f"{v26['날']} 거래소 일별 PER {v26['거래소 PER']}배, 그날까지 일별 백분위 {v26['거래소 PER_백분위_일별']}(월말 기준 {v26['거래소 PER_백분위_월말']}) | "
       f"2007 {PKV['2007']['거래소 PER']}배 {PKV['2007']['거래소 PER_백분위_일별']}/{PKV['2007']['거래소 PER_백분위_월말']}"),
 "8": ("안 나옴" if den_step["고점_뒤_첫_계단_달"] is not None and den_step["고점_뒤_첫_계단_달"] == den_step["매핑이_기대한_달"] else "나옴",
       f"고점 달 {den_step['고점_달']} 분모 {den_step['고점_달_그날_이익_조']}조 → 고점 뒤 첫 계단 {den_step['고점_뒤_첫_계단_달']}(매핑이 기대한 달 {den_step['매핑이_기대한_달']}) {den_step['첫_계단_뒤_이익_조']}조, "
       f"같은 주가로 {den_step['고점_달_말_PER']}배 → {den_step['같은_주가_고점_달_말_PER']}배(고점일 {den_step['고점일_PER']} → {den_step['같은_주가_고점일_PER']}) | 사이 달 {den_step['사이_달_그날_이익']}"),
 "9": ("나옴" if dec26.이익_몫_퍼센트 < DEC_LINE else "안 나옴",
       f"2026 사후 분해 {DEC_MAIN}개월 이익 몫 {dec26.이익_몫_퍼센트:.1f}%(선 {DEC_LINE:g}) | "
       + " · ".join(f"{r_.고점} {r_.창}개월 {r_.이익_몫_퍼센트:.0f}%({r_.끌어올린_쪽})" for r_ in TDEC.itertuples())),
}
for c, (v, why) in JUDGE3.items(): print(f"주장 {c} 버리는 결과: {v} — {why}")

# %%
# key_numbers.json — 이 절의 칸 「three_values」
kn_update("three_values", dict(
    params=PARAMS3, inputs_sha256=INPUTS, src_sha256=sha("peaks_src.py") if Path("peaks_src.py").exists() else None,
    고점={t: {kk: (rd(v, 3) if isinstance(v, float) else v) for kk, v in r.items()} for t, r in PKV.items()},
    항등식={f"{r_.고점} {r_.벌}": dict(시가총액_조=rd(r_.고점일_시가총액_조, 1), 이익_조=rd(r_.이익_조, 2), 이익_기간=r_.이익_기간, GDP_조=rd(r_.GDP_조, 1), GDP_분기_끝=r_.GDP_분기_끝,
                                    PER=rd(r_.PER, 3), 이익GDP=rd(r_.이익GDP, 3), 시가총액GDP=rd(r_.시가총액GDP, 2)) for r_ in TID.itertuples()},
    항등식_잔차_최대=ID_RESID, PER_분모_계단=den_step,
    사후_분해={f"{r_.고점} {r_.창}개월": dict(시작일=r_.시작일, 시가총액_배=rd(r_.시가총액_배, 3), 이익_배=rd(r_.이익_배, 3), 시작_사후PER=rd(r_.시작_사후PER, 2),
                                         끝_사후PER=rd(r_.끝_사후PER, 2), 이익_몫_퍼센트=rd(r_.이익_몫_퍼센트, 1), 끌어올린_쪽=r_.끌어올린_쪽) for r_ in TDEC.itertuples()},
    판정={c: dict(결과=v, 근거=why) for c, (v, why) in JUDGE3.items()},
    written_utc=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")))
print("저장:", KN_PATH, "· t_three.csv · t_identity.csv · t_per_denominator.csv · t_per_steps_daily.csv · t_decomp.csv")

# %% [markdown]
# ### 대조 — 탐색값(`a3`·`a10`·`a13`·`a14`)과 일 「결론 셈 먼저 다른 길로」(`saeteul-recheck`)
# 그 파일들이 있는 곳(만든 사람의 컴퓨터)에서만 돈다. 없으면 건너뛴다. 산출 `out/peaks/diff_three.csv`.
# `a3`·`a10`은 같은 정의를 그 로그의 달(월말 값)에서 다시 내어 견준다(재현). 고점일 값은 정의가 달라 차이가 나는 것이 맞다 — 비고 칸에 적는다.

# %%
EX3 = SCR / "saeteul-explore-3"
need3 = [EX3 / "a3.log", EX4 / "a10.log", EX4 / "a13.log", EX4 / "a14.log", RCK / "recheck.log", RCK / "t_three_values.csv", RCK / "recheck_out.json"]
if all(p.exists() for p in need3):
    DIF3 = []
    def add3(item, mine, src, ref, tol, note=""):
        if mine is None or ref is None or (isinstance(mine, float) and np.isnan(mine)):
            d = None; same = False
        else:
            d = round(float(mine) - float(ref), 6); same = abs(d) <= tol + 1e-9
        DIF3.append(dict(항목=item, 이_노트북=None if mine is None else rd(mine, 4), 대조=src, 대조_값=ref, 차이=d, 허용=tol, 같음=same, 비고=note))
    # 확인 방법: 2026-06-22 일별 PER = 탐색 환산값 24.8배, 분모 이익 300.5조·494.6조
    for ln in (EX4 / "a14.log").read_text().splitlines():
        m = re.match(r"(\d{4}) 고점일 거래소PER ([\d.]+) \| 이익/GDP 그날 보이던 ([\d.]+) pct ([\d.]+)", ln)
        if m:
            t = m.group(1)
            add3(f"a14 {t} 고점일 거래소 PER(배)", PKV[t]["거래소 PER"], "a14.log", float(m.group(2)), 0.005, "탐색은 월말 PER × 고점일/월말 지수(환산), 이 노트북은 거래소 일별 실제 값")
            add3(f"a14 {t} 이익/GDP(%)", PKV[t]["이익/GDP"], "a14.log", float(m.group(3)), 0.005, "탐색은 고점 가까운 달 말 값·직전 분기 GDP, 이 노트북은 고점일 값·GDP 석 달 늦춤")
            add3(f"a14 {t} 이익/GDP 백분위(월말)", PKV[t]["이익/GDP_백분위_월말"], "a14.log", float(m.group(4)), 0.05, "위와 같음")
    for ln in (EX4 / "a13.log").read_text().splitlines():
        m = re.match(r"(\d{4}-\d{2}) 거래소PER ([\d.]+) 든 이익\(조\) ([\d.]+)", ln)
        if m:
            p = pd.Period(m.group(1), "M")
            add3(f"a13 {p} 월말 거래소 PER(배)", PER[p], "a13.log", float(m.group(2)), 0.005)
            add3(f"a13 {p} 그날 이익(조, 월말 시가총액 ÷ 월말 PER)", Em[p], "a13.log", float(m.group(3)), 0.05)
    # 결론 셈 먼저 다른 길로 — 고점일 시가총액, 세 값과 백분위
    rk = json.loads((RCK / "recheck_out.json").read_text())
    for t, v in rk["mc_pk"].items(): add3(f"recheck {t} 고점일 시가총액(조)", PKV[t]["고점일_시가총액_조"], "recheck_out.json", round(v, 1), 0.05)
    tv = pd.read_csv(RCK / "t_three_values.csv", dtype={"고점": str}).set_index("고점")
    for t in tv.index:
        for a_, b_ in (("DY_일별", "배당수익률_백분위_일별"), ("DY_월말", "배당수익률_백분위_월말"), ("PER_일별", "거래소 PER_백분위_일별"), ("PER_월말", "거래소 PER_백분위_월말")):
            add3(f"recheck {t} {b_}", PKV[t][b_], "t_three_values.csv", float(tv.loc[t, a_]), 0.05)
        add3(f"recheck {t} 이익/GDP 백분위(직전 분기 GDP)", PKV[t]["이익/GDP_백분위_월말"], "t_three_values.csv", float(tv.loc[t, "EG_월말"]), 0.05,
             "recheck 본 판정은 직전 분기 GDP, 이 노트북은 석 달 늦춤 — 늦춘 정의 대조는 아래 「GDP 늦춘」 줄")
    rl = (RCK / "recheck.log").read_text().splitlines()
    for ln in rl:
        m = re.match(r"\s+(\d{4}) 이익/GDP ([\d.]+)% 백분위 일별 ([\d.]+) · 월말 ([\d.]+) \| 배당수익률 백분위 일별 ([\d.]+)", ln)
        if m:
            t = m.group(1)
            add3(f"recheck(GDP 늦춘) {t} 이익/GDP(%)", PKV[t]["이익/GDP"], "recheck.log 곁", float(m.group(2)), 0.005)
            add3(f"recheck(GDP 늦춘) {t} 이익/GDP 백분위 일별", PKV[t]["이익/GDP_백분위_일별"], "recheck.log 곁", float(m.group(3)), 0.05)
            add3(f"recheck(GDP 늦춘) {t} 이익/GDP 백분위 월말", PKV[t]["이익/GDP_백분위_월말"], "recheck.log 곁", float(m.group(4)), 0.05)
        m = re.match(r"(배당수익률|거래소 PER|시총/GDP)\s+(.*)$", ln)
        if m:
            cells = re.findall(r"([-\d.]+) \| ([\d.]+) \| ([\d.]+)", m.group(2)); nm = {"시총/GDP": "시가총액/GDP"}.get(m.group(1), m.group(1))
            for t, (v, a_, b_) in zip([str(p.year) for p in PEAKS], cells):
                note = "recheck는 직전 분기 GDP(2026만 같은 분기)" if nm == "시가총액/GDP" else ""
                add3(f"recheck {t} {nm} 값", PKV[t][nm], "recheck.log ③", float(v), 0.005, note)
    # a10 [감사 1] — 사후 항등식(같은 기간 이익·GDP)을 a10의 달 월말 값으로 재현
    a3m = {}
    for ln in (EX3 / "a3.log").read_text().splitlines():
        m = re.match(r"(\d{4}) (\d{4}-\d{2})→(\d{4}-\d{2}): 시총 (\d+)→(\d+)조\(×([\d.]+)\) 이익 ([\d.]+)→([\d.]+)\(×([\d.]+)\) PER ([\d.]+)→([\d.]+) \| 이익 몫 (-?\d+)%", ln)
        if m: a3m.setdefault(m.group(1), []).append(m.groups())
    for ln in (EX4 / "a10.log").read_text().splitlines():
        m = re.match(r"\s+(\d{4}) ([\d.]+)% = ([\d.]+)배 × ([\d.]+)%\s+\(이익 ([\d.]+)조, GDP (\d+)조\)", ln)
        if m and m.group(1) in a3m:
            t = m.group(1); P = pd.Period(a3m[t][0][2], "M"); e_, lab, src, g_, gq_ = post(P)
            note = f"a10 달 {P} 월말 값으로 재현(이 노트북 본 값은 고점일)"
            add3(f"a10 {t} 사후 시가총액/GDP(%)", 100 * mc[P] / g_, "a10.log", float(m.group(2)), 0.05, note)
            add3(f"a10 {t} 사후 PER(배)", mc[P] / e_, "a10.log", float(m.group(3)), 0.05, note)
            add3(f"a10 {t} 사후 이익/GDP(%)", 100 * e_ / g_, "a10.log", float(m.group(4)), 0.005, note)
            add3(f"a10 {t} 사후 이익(조)", e_, "a10.log", float(m.group(5)), 0.05, note)
            add3(f"a10 {t} 같은 기간 GDP(조)", g_, "a10.log", float(m.group(6)), 0.5, note)
    # a3 — 사후 분해를 a3의 달(월말 값)로 재현
    for t, lst in a3m.items():
        for (_, S, P, m0, m1, xm, e0, e1, xe, p0, p1, sh) in lst:
            S, P = pd.Period(S, "M"), pd.Period(P, "M"); w = (P - S).n
            E0, E1 = post(S)[0], post(P)[0]; dm = np.log(mc[P] / mc[S]); de = np.log(E1 / E0)
            note = f"a3 달 {S}→{P} 월말 값으로 재현"
            add3(f"a3 {t} {w}개월 시가총액 배", mc[P] / mc[S], "a3.log", float(xm), 0.005, note)
            add3(f"a3 {t} {w}개월 이익 {S}→{P}(조)", E1, "a3.log", float(e1), 0.05, note); add3(f"a3 {t} {w}개월 시작 이익(조)", E0, "a3.log", float(e0), 0.05, note)
            add3(f"a3 {t} {w}개월 이익 몫(%)", 100 * de / dm, "a3.log", float(sh), 0.5, note)
            r_ = TDEC[(TDEC.고점 == t) & (TDEC.창 == w)].iloc[0]
            add3(f"a3 {t} {w}개월 이익 몫(%) — 고점일 정의", r_.이익_몫_퍼센트, "a3.log", float(sh), 0.5, f"이 노트북 본 값: {r_.시작일}→{r_.끝일}(고점일), a3는 {S}→{P} 월말")
    DIFT3 = pd.DataFrame(DIF3); DIFT3.to_csv(OUTP / "diff_three.csv", index=False)
    print(f"대조 {len(DIFT3)}개 · 같음 {int(DIFT3.같음.sum())} · 다름 {int((~DIFT3.같음).sum())}")
    with pd.option_context("display.max_colwidth", 70, "display.width", 250):
        print(DIFT3[~DIFT3.같음].to_string(index=False))
else:
    print("탐색·대조 파일이 없어 대조를 건너뜀:", [str(p) for p in need3 if not p.exists()])

# %% [markdown]
# ## 「회사별 공시 집계」 — v15 원자료(`raw/dart/`)를 읽기만 해서 낸 2026년 이익 값
#
# v15 노트북(`notebook_src.py`) 2.2~2.4절(회사별 분기 순이익 → 단위 오류·결산월·금융업 거르기 → 분기 합)과 3.1·3.6~3.6b절(금융업 시가총액, 두 회사 몫, 지주회사 겹친 몫)을
# 이 파일 안에 옮겨 다시 셈한다. v15 파일·산출(`out/`·`data/derived/`)은 쓰지 않고, 정의(두 회사·국면·금융업 판정·단위 오류 예외·지주회사·지분법손익 보고값)는
# `notebook_src.py` 글자에서 읽는다 — 손으로 옮겨 적지 않는다.
# - **사후 분해 실측**: 금융업 제외 시가총액(ECOS 시가총액 − 금융위원회 종목별 금융업 시가총액)과 금융업 제외 네 분기 순이익으로 Δln 시가총액 = Δln 이익 + Δln PER(TTM). 국면 2024Q4→2026Q2(v15 `PHASE_Q`), 범위는 시작 셋(v15 `STARTS_Q`) × 네 벌(본값·지주회사 겹친 몫 뺌·1분기 지연·둘 다).
# - **고점 뒤 네 분기 이익**: 고점 분기(2026Q2) → 다음 분기(2026Q3) 네 분기 합, 금융업 포함·제외. **3분기 한 분기**: 금융업 제외 순이익·영업이익의 직전 분기 대비.
# - **두 회사 몫**: 국면의 네 분기 순이익 증가분 가운데 삼성전자·SK하이닉스 몫, 지난 반도체 하강기(2018Q1→2020Q1) 두 회사 네 분기 순이익 변화.
# - **거래소 PER 분모와의 비율**: 앞 절 「세 값」의 사후 이익(거래소 PER 분모를 그 분기로 당긴 값, `TT`) ÷ 같은 분기 금융업 포함 네 분기 순이익.

# %%
import ast, zipfile, html as _html
V15_SRC = Path("notebook_src.py").read_text(encoding="utf-8")
def v15_lit(pat):
    """v15 소스에서 정의 한 줄을 찾아 파이썬 값으로 읽는다(하나만 있어야 함)."""
    m = re.findall(pat, V15_SRC, re.M); assert len(m) == 1, (pat, len(m)); return ast.literal_eval(m[0])
def v15_has(*snips):
    for s_ in snips: assert s_ in V15_SRC, f"v15 소스에 이 식이 없다 — 옮긴 정의가 v15와 다르다: {s_}"
D_TWO = v15_lit(r"^TWO = (\{.*?\})")
D_PHASE = v15_lit(r"^PHASE_Q = (\(.*?\));"); D_STARTS = v15_lit(r"; STARTS_Q = (\[.*?\])")
D_FSC_DAYS = v15_lit(r"^FSC_DAYS = (\(.*?\))")
D_KEEP = v15_lit(r"^\s+KEEP = (\{.*?\})")
D_FIN_IND = v15_lit(r"^\s+fin_ind = (\{.*?\})")
D_FIN_NAME = v15_lit(r'kind\.name\.str\.contains\(("[^"]+")\)')
D_HOLD = v15_lit(r"^\s+HOLD = (\{.*?\})")
_eqg = re.search(r"EQG = \{(.*?)\}\s+# 백만원", V15_SRC, re.S).group(1)
D_EQG = {k_: (int(v_), d_, s_) for k_, v_, d_, s_ in re.findall(r'"([^"]+)": \((-?\d+), (_d\d\d), "([^"]+)"\)', _eqg)}
D_DOCS = dict(zip(("_d24", "_d25", "_d26"), re.search(r'_doc_text\(f"doc_402340_\{rn\}\.zip"\) for rn in (\(.*?\))\)', V15_SRC).group(1) and
                  ast.literal_eval(re.search(r'_doc_text\(f"doc_402340_\{rn\}\.zip"\) for rn in (\(.*?\))\)', V15_SRC).group(1))))
D_SKF = [f_ for f_, _ in ast.literal_eval(re.search(r'for f_, y_ in (\(\(.*?\)\)):', V15_SRC).group(1))]
v15_has("(q.ni.abs() > 10 * q.equity) & (q.ni.abs() > 5e11)", "G.n < 0.9 * G.n.rolling(4).median().shift(1)",
        'w["Q4"] = w["11011"] - w[["11013", "11012", "11014"]].sum(axis=1, min_count=3)',
        'r.loc[(r.reprt_code == "11013") & r.amt.isna(), "amt"] = r["add"]',
        'w["11014"] = w["11014"].fillna(wa.get("11014") - wa.get("11012"))',
        "pre_ = d.stock_code.map(LON).to_numpy() > qe_.to_numpy(); post_ = d.stock_code.map(DEL).to_numpy() <= qe_.to_numpy()",
        'non12 = set(kind.loc[kind.fye != "12월", "stock_code"])',
        'OV = pd.DataFrame({"하이닉스 분기 순이익(조)": hx_ni, "유효 비율": rate_q, "겹친 이익 분기(조)": 2 * rate_q * hx_ni})',
        '"겹친 시총(조)": sq + min(sk, SK_STAKE[year] * sq)',
        'SP[0] = SP[0][~((SP[0].bsns_year == "2026") & (SP[0].reprt_code == "11014"))]')
print("v15 정의(소스에서 읽음):", dict(두_회사=D_TWO, 국면=D_PHASE, 시작=D_STARTS, 금융업_시총_날=len(D_FSC_DAYS), 단위오류_예외=D_KEEP,
      지주회사=D_HOLD, 지분법손익_보고값={k_: v_[0] for k_, v_ in D_EQG.items()}))

def raw2(rel):
    """manifest sha 대조 뒤 경로. manifest에 sha가 없는 파일은 sha만 기록하고 표시한다."""
    p = RAW / rel                                   # manifest 열쇠는 파일 이름 또는 「폴더/파일 이름」(holdco)
    ent = manifest.get(rel) or manifest.get(f"{p.parent.name}/{p.name}") or manifest.get(p.name) or {}
    h = sha(p); INPUTS[rel] = h
    if "sha256" in ent: assert ent["sha256"] == h, f"manifest sha 불일치: {rel}"
    else: NO_SHA.append(rel)
    return p
NO_SHA = []

# %%
def dart_pipeline():
    """v15 2.2~2.4·3.1·3.6~3.6b를 옮긴 것 — 함수 안에서만 이름을 써서 앞 절 변수와 섞이지 않게 한다."""
    # KIND 상장 목록(지금 상장사 + 상장폐지)
    txt = raw2("kind/kind_kospi.html").read_bytes().decode("euc-kr", "replace"); rows = []
    for tr in re.findall(r"<tr>(.*?)</tr>", txt, re.S)[1:]:
        c = [_html.unescape(re.sub(r"<[^>]+>|&nbsp;", "", x)).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        if len(c) >= 7: rows.append({"name": c[0], "stock_code": c[2].zfill(6), "industry": c[3], "listed_on": c[5], "fye": c[6]})
    kind = pd.DataFrame(rows)
    KD = pd.read_csv(raw2("kind/kind_delisted.csv"), dtype=str)
    kind = pd.concat([kind, KD[["name", "stock_code", "industry", "listed_on", "fye", "delisted_on"]]], ignore_index=True)
    assert kind.stock_code.is_unique
    # 원자료: 지금 상장사 + 2026Q3 재수집(교체) + 상장폐지 회사, 완전 중복 하나만
    raw_a = pd.read_csv(raw2("dart/multi_acnt_raw.csv"), dtype=str)
    raw_q3 = pd.read_csv(raw2("dart/multi_acnt_2026q3_raw.csv"), dtype=str)
    raw_d = pd.read_csv(raw2("dart/multi_acnt_delisted_raw.csv"), dtype=str)
    assert list(raw_d.columns) == list(raw_a.columns) and not set(raw_d.stock_code) & set(raw_a.stock_code)
    old_q3 = (raw_a.bsns_year == "2026") & (raw_a.reprt_code == "11014")
    assert set(raw_q3.bsns_year) == {"2026"} and set(raw_q3.reprt_code) == {"11014"}
    raw0 = pd.concat([raw_a[~old_q3], raw_q3.reindex(columns=raw_a.columns), raw_d], ignore_index=True).drop_duplicates().reset_index(drop=True)
    def prep(r):
        r = r.copy()
        num = lambda s: pd.to_numeric(s.fillna("").str.replace(",", "", regex=False).replace({"-": "", "": None}), errors="coerce")
        r["amt"], r["add"] = num(r.thstrm_amount), num(r.thstrm_add_amount)
        r["acct"] = r.account_nm.str.replace(r"\(손실\)", "", regex=True); return r
    def cum_q1(r):
        r.loc[(r.reprt_code == "11013") & r.amt.isna(), "amt"] = r["add"]; return r
    SP = [pd.read_csv(raw2(f"dart/{f}"), dtype=str) for f in ("supp_cfs_quarters.csv", "del_supp_cfs_quarters.csv", "q3_supp_cfs_quarters.csv")]
    SP[0] = SP[0][~((SP[0].bsns_year == "2026") & (SP[0].reprt_code == "11014"))]
    supp = pd.concat(SP, ignore_index=True); assert not supp.duplicated(["stock_code", "bsns_year", "reprt_code"]).any()
    raw = cum_q1(prep(pd.concat([raw0, supp.reindex(columns=raw0.columns)], ignore_index=True)))
    def pick(r, acct):
        d = r[r.acct == acct].copy()
        has = d[(d.reprt_code == "11011") & (d.fs_div == "CFS")][["stock_code", "bsns_year"]].drop_duplicates().assign(use="CFS")
        d = d.merge(has, on=["stock_code", "bsns_year"], how="left"); d["use"] = d["use"].fillna("OFS")
        h = set(d.loc[(d.bsns_year == "2026") & (d.fs_div == "CFS"), "stock_code"])
        d.loc[(d.bsns_year == "2026") & d.stock_code.isin(h), "use"] = "CFS"
        d = d[d.fs_div == d.use].assign(_na=lambda x: x.amt.isna()).sort_values("_na", kind="stable")
        return d.drop_duplicates(["stock_code", "bsns_year", "reprt_code"]).drop(columns="_na")
    def quarters(r, acct):
        ni_ = pick(r, acct)
        w = ni_.pivot_table(index=["stock_code", "bsns_year"], columns="reprt_code", values="amt", aggfunc="first")
        wa = ni_.pivot_table(index=["stock_code", "bsns_year"], columns="reprt_code", values="add", aggfunc="first").reindex(w.index)
        w["11012"] = w["11012"].fillna(wa.get("11012") - w["11013"])
        w["11014"] = w["11014"].fillna(wa.get("11014") - wa.get("11012"))
        w["Q4"] = w["11011"] - w[["11013", "11012", "11014"]].sum(axis=1, min_count=3)
        w = w.rename(columns={"11013": "Q1", "11012": "Q2", "11014": "Q3"})[["Q1", "Q2", "Q3", "Q4"]]
        qq = w.stack().rename("ni").reset_index(); qq.columns = ["stock_code", "year", "q", "ni"]
        return qq.dropna(subset=["ni"])
    LON = pd.to_datetime(kind.set_index("stock_code").listed_on); DEL = pd.to_datetime(kind.set_index("stock_code").delisted_on)
    assert LON.notna().all()
    def listed(d):
        assert set(d.stock_code) <= set(kind.stock_code)
        qe_ = pd.PeriodIndex.from_fields(year=d.year.astype(int), quarter=d.q.str[1].astype(int), freq="Q").end_time.normalize()
        pre_ = d.stock_code.map(LON).to_numpy() > qe_.to_numpy(); post_ = d.stock_code.map(DEL).to_numpy() <= qe_.to_numpy()
        return d[~(pre_ | post_)].copy()
    q = listed(quarters(raw, "당기순이익"))
    eq = pick(raw, "자본총계")
    eqy = eq.assign(a=eq.amt.abs()).groupby(["stock_code", "bsns_year"]).a.min().rename("equity").reset_index().rename(columns={"bsns_year": "year"})
    q = q.merge(eqy, on=["stock_code", "year"], how="left")
    flag = q[(q.ni.abs() > 10 * q.equity) & (q.ni.abs() > 5e11)]
    drop = {(s_, y_) for s_, y_ in zip(flag.stock_code, flag.year) if (s_, y_) not in D_KEEP}
    q = q[[(s_, y_) not in drop for s_, y_ in zip(q.stock_code, q.year)]]
    non12 = set(kind.loc[kind.fye != "12월", "stock_code"])
    q = q[~q.stock_code.isin(non12)].copy()
    q["period"] = pd.PeriodIndex.from_fields(year=q.year.astype(int), quarter=q.q.str[1].astype(int), freq="Q")
    kind["fin"] = kind.industry.isin(D_FIN_IND) | ((kind.industry == "기타 금융업") & kind.name.str.contains(D_FIN_NAME))
    fin_codes = set(kind.loc[kind.fin, "stock_code"])
    q_all = q.copy(); q = q[~q.stock_code.isin(fin_codes)].copy()
    assert not set(q[(q.period >= pd.Period("2016Q1")) & (q.period <= pd.Period("2023Q4"))].stock_code) & fin_codes
    def agg(d):
        G = d.groupby("period").agg(ni=("ni", "sum"), n=("ni", "size")); G["ni"] /= 1e12
        G["complete"] = ~(G.n < 0.9 * G.n.rolling(4).median().shift(1)); G.loc[~G.complete, "ni"] = np.nan; return G
    Q = agg(q)
    Q["two"] = q[q.stock_code.isin(D_TWO)].groupby("period").ni.sum() / 1e12; Q.loc[~Q.complete, "two"] = np.nan
    Q["ttm"] = Q.ni.rolling(4).sum(); Q["two_ttm"] = Q.two.rolling(4).sum()
    QA = agg(q_all); Q["ni_all"] = QA.ni; Q["ttm_all"] = QA.ni.rolling(4).sum()
    LAST = Q.ni.last_valid_index()
    # 영업이익(v15 3.6b와 같은 처리 — 순이익 쪽 단위 오류와 합쳐 뺀다)
    qo = listed(quarters(raw, "영업이익")).merge(eqy, on=["stock_code", "year"], how="left")
    flag_o = qo[(qo.ni.abs() > 10 * qo.equity) & (qo.ni.abs() > 5e11)]
    drop_o = drop | {(a, b) for a, b in zip(flag_o.stock_code, flag_o.year) if (a, b) not in D_KEEP}
    qo = qo[[(a, b) not in drop_o for a, b in zip(qo.stock_code, qo.year)]]
    qo = qo[~qo.stock_code.isin(non12) & ~qo.stock_code.isin(fin_codes)].copy()
    qo["period"] = pd.PeriodIndex.from_fields(year=qo.year.astype(int), quarter=qo.q.str[1].astype(int), freq="Q")
    QO = agg(qo); QO["ttm"] = QO.ni.rolling(4).sum()
    # 금융업 시가총액(금융위원회 분기 마지막 거래일 종목별, 우선주는 앞 5자리로)
    fin5 = {c[:5] for c in fin_codes}; FSC = {}; FSCD = {}
    for d in D_FSC_DAYS:
        s_ = pd.read_csv(raw2(f"fsc/st_{d}.csv"), dtype=str); assert set(s_.basDt) == {d}
        s_ = s_[s_.mrktCtg == "KOSPI"].copy(); assert s_.srtnCd.is_unique
        s_["amt"] = s_.mrktTotAmt.astype(float) / 1e12; s_["fin"] = s_.srtnCd.str[:5].isin(fin5)
        qk = pd.Period(pd.to_datetime(d), "Q"); FSC[qk] = s_.amt[s_.fin].sum(); FSCD[qk] = s_
    qe = mc[mc.index.month % 3 == 0]; qe.index = qe.index.asfreq("Q")
    T = Q.join(qe.rename("mcap")); T["fin_mcap"] = pd.Series(FSC); T["mcap_x"] = T.mcap - T.fin_mcap
    T["ttm_lag1"] = T.ttm.shift(1)
    for qk, s_ in FSCD.items(): assert abs(s_.amt.sum() / T.loc[qk, "mcap"] - 1) < 0.01, qk
    # 지주회사 겹친 몫(v15 3.6b v4.10)
    HD = RAW / "dart" / "holdco"
    def doc_text(rn):
        with zipfile.ZipFile(raw2(f"dart/holdco/doc_402340_{rn}.zip")) as z_:
            return "".join(z_.read(n).decode("utf-8", "ignore") for n in z_.namelist())
    docs = {k_: doc_text(rn) for k_, rn in D_DOCS.items()}
    for k_, (v_, d_, _) in D_EQG.items(): assert f"{abs(v_):,}" in docs[d_], f"지분법손익 {k_} {v_}이 저장한 원문에 없다"
    hx_ni = q[q.stock_code == "000660"].groupby("period").ni.sum().reindex(Q.index) / 1e12
    qs_ = lambda y, n=4: [pd.Period(f"{y}Q{kk}", "Q") for kk in range(1, n + 1)]
    RATE = {y: D_EQG[k_][0] / 1e6 / hx_ni[qs_(y, n)].sum() for y, k_, n in ((2023, "2023", 4), (2024, "2024", 4), (2025, "2025", 4), (2026, "2026 1~3분기", 3))}
    rate_q = pd.Series([RATE.get(p_.year, np.nan) for p_ in Q.index], index=Q.index)
    ovt = (2 * rate_q * hx_ni).rolling(4).sum(); ovt1 = ovt.shift(1)
    sk = {}
    for f_ in D_SKF:
        for x_ in json.loads(raw2(f"dart/holdco/{f_}").read_text())["list"]:
            if x_["nm"].startswith("SK㈜") and x_["stock_knd"].startswith("의결권"):
                yy = int(x_["stlm_dt"][:4]); sk[yy] = float(x_["trmend_posesn_stock_qota_rt"]) / 100; sk.setdefault(yy - 1, float(x_["bsis_posesn_stock_qota_rt"]) / 100)
    hold5 = {c[:5] for c in D_HOLD}; assert hold5 == {"40234", "03473"}
    ovmc = {}
    for p_ in T.loc[D_STARTS[0]:LAST].index:
        s_ = FSCD[p_]; sq = s_.amt[s_.srtnCd.str[:5] == "40234"].sum(); skm = s_.amt[s_.srtnCd.str[:5] == "03473"].sum()
        ovmc[p_] = sq + min(skm, sk[p_.year] * sq)
    ovmc = pd.Series(ovmc)
    return dict(Q=Q, QO=QO, T=T, LAST=LAST, ovt=ovt, ovt1=ovt1, ovmc=ovmc, RATE=RATE, SK=sk,
                n_firms=int(q.stock_code.nunique()), n_drop=len(drop), n_fin=len(fin_codes), n_non12=len(non12))

DP = dart_pipeline()
Qd, QOd, Td, LASTd = DP["Q"], DP["QO"], DP["T"], DP["LAST"]
END_Q = pd.Period(D_PHASE[1], "Q"); P0_Q = pd.Period(D_PHASE[0], "Q")
print("회사별 공시 집계:", dict(회사=DP["n_firms"], 단위오류_뺀_회사연도=DP["n_drop"], 금융업_판정=DP["n_fin"], 비12월=DP["n_non12"],
      완결_분기=f"{Qd.ni.first_valid_index()}~{LASTd}", 미완결=list(Qd.index[~Qd.complete].astype(str)), 원자료_manifest_sha_없음=NO_SHA))
print(Td.loc["2024Q3":LASTd, ["n", "ni", "ni_all", "ttm", "ttm_all", "two_ttm", "mcap", "fin_mcap", "mcap_x"]].round(2).to_string())

# %%
# 사후 분해 실측 — 시작 셋 × 네 벌, 끝 = 국면 끝(고점 분기)
def dshare(m0, m1, e0, e1): return 100 * np.log(e1 / e0) / np.log(m1 / m0)
ovt, ovt1, ovmc = DP["ovt"], DP["ovt1"], DP["ovmc"]
COMBd = {}
for s0 in D_STARTS:
    s0 = pd.Period(s0, "Q"); m0, m1 = Td.loc[s0, "mcap_x"], Td.loc[END_Q, "mcap_x"]; om0, om1 = ovmc[s0], ovmc[END_Q]
    COMBd[str(s0)] = {"본값": dshare(m0, m1, Td.loc[s0, "ttm"], Td.loc[END_Q, "ttm"]),
                      "겹친 몫만 뺌": dshare(m0 - om0, m1 - om1, Td.loc[s0, "ttm"] - ovt[s0], Td.loc[END_Q, "ttm"] - ovt[END_Q]),
                      "1분기 지연만": dshare(m0, m1, Td.loc[s0, "ttm_lag1"], Td.loc[END_Q, "ttm_lag1"]),
                      "1분기 지연 + 겹친 몫 뺌": dshare(m0 - om0, m1 - om1, Td.loc[s0, "ttm_lag1"] - ovt1[s0], Td.loc[END_Q, "ttm_lag1"] - ovt1[END_Q])}
COMBd = pd.DataFrame(COMBd).T
DEC_REAL = float(COMBd.loc[str(P0_Q), "본값"]); DEC_RANGE = (float(COMBd.values.min()), float(COMBd.values.max()))
print(f"사후 분해 실측(금융업 제외, {P0_Q}→{END_Q}) 이익 몫 {DEC_REAL:.1f}% · 범위 {DEC_RANGE[0]:.1f}~{DEC_RANGE[1]:.1f}%"); print(COMBd.round(1).to_string())

# 고점 뒤 네 분기 이익, 3분기 한 분기, 두 회사 몫
nq = END_Q + 1; assert LASTd >= nq, f"고점 다음 분기({nq}) 실적이 아직 완결되지 않았다 — 마지막 완결 {LASTd}"
AFTER = {nm: dict(고점_분기=rd(Td.loc[END_Q, c], 2), 다음_분기=rd(Td.loc[nq, c], 2), 변화_퍼센트=rd(100 * (Td.loc[nq, c] / Td.loc[END_Q, c] - 1), 2))
         for nm, c in (("금융업 포함", "ttm_all"), ("금융업 제외", "ttm"))}
QTR = {"순이익(금융업 제외)": (Qd.loc[END_Q, "ni"], Qd.loc[nq, "ni"]), "영업이익(금융업 제외)": (QOd.loc[END_Q, "ni"], QOd.loc[nq, "ni"])}
QTR = {k_: dict(직전_분기_조=rd(a, 2), 그_분기_조=rd(b, 2), 직전_분기_대비_퍼센트=rd(100 * (b / a - 1), 2)) for k_, (a, b) in QTR.items()}
d_tot = Td.loc[END_Q, "ttm"] - Td.loc[P0_Q, "ttm"]; d_two = Td.loc[END_Q, "two_ttm"] - Td.loc[P0_Q, "two_ttm"]
TWO_SH = dict(시작_조=rd(Td.loc[P0_Q, "ttm"], 2), 끝_조=rd(Td.loc[END_Q, "ttm"], 2), 증가_조=rd(d_tot, 2), 두_회사_증가_조=rd(d_two, 2), 두_회사_기여도_퍼센트=rd(100 * d_two / d_tot, 2))
DN0, DN1 = pd.Period("2018Q1", "Q"), pd.Period("2020Q1", "Q")       # 지난 반도체 하강기 — v15 3.5 (A)·DOWN2와 같은 분기
v15_has('a0, a1 = pd.Period("2018Q1"), pd.Period("2020Q1")', '"두 회사 변화(%)": r(100 * (T.loc["2020Q1", "two_ttm"] / T.loc["2018Q1", "two_ttm"] - 1), 1)')
DOWN = dict(두_회사_시작_조=rd(Td.loc[DN0, "two_ttm"], 2), 두_회사_끝_조=rd(Td.loc[DN1, "two_ttm"], 2), 두_회사_변화_퍼센트=rd(100 * (Td.loc[DN1, "two_ttm"] / Td.loc[DN0, "two_ttm"] - 1), 2),
            전체_변화_퍼센트=rd(100 * (Td.loc[DN1, "ttm"] / Td.loc[DN0, "ttm"] - 1), 2))
print("고점 뒤 네 분기 이익:", AFTER); print("3분기 한 분기:", QTR); print("두 회사 몫:", TWO_SH, "| 지난 하강기:", DOWN)

# 거래소 PER 분모(앞 절 TT — 그 분기로 당긴 사후 이익) ÷ 금융업 포함 네 분기 순이익
RAT = pd.DataFrame({"거래소_분모_조": pd.Series({qq: v[0] for qq, v in TT.items()}), "읽은_달": pd.Series({qq: v[1] for qq, v in TT.items()}),
                    "공시_금융업_포함_조": Td.ttm_all, "공시_금융업_제외_조": Td.ttm}).dropna(subset=["거래소_분모_조", "공시_금융업_포함_조"])
RAT["분모_나누기_금융업_포함"] = RAT.거래소_분모_조 / RAT.공시_금융업_포함_조; RAT["분모_나누기_금융업_제외"] = RAT.거래소_분모_조 / RAT.공시_금융업_제외_조
RAT_W = RAT.loc[P0_Q:]
print(f"거래소 PER 분모 ÷ 회사별 공시 집계({P0_Q}~):"); print(RAT_W.round(3).to_string())

T_DART = Td.loc["2015Q1":LASTd, ["n", "ni", "ni_all", "ttm", "ttm_all", "two", "two_ttm", "mcap", "fin_mcap", "mcap_x", "ttm_lag1"]].copy()
T_DART["영업이익"] = QOd.ni; T_DART["영업이익_ttm"] = QOd.ttm; T_DART["겹친_이익_ttm"] = ovt; T_DART["겹친_시총"] = ovmc
T_DART.assign(분기=T_DART.index.astype(str)).to_csv(OUTP / "t_dart_quarters.csv", index=False)
COMBd.assign(시작=COMBd.index).to_csv(OUTP / "t_dart_decomp.csv", index=False)

# %%
kn_update("dart", dict(
    inputs_sha256={k_: v_ for k_, v_ in INPUTS.items() if k_.startswith(("dart/", "kind/", "fsc/"))}, manifest_sha_없음=NO_SHA,
    v15_src_sha256=sha("notebook_src.py"), src_sha256=sha("peaks_src.py"),
    v15_정의=dict(두_회사=D_TWO, 국면=list(D_PHASE), 시작=D_STARTS, 지주회사=D_HOLD),
    회사=DP["n_firms"], 마지막_완결_분기=str(LASTd),
    사후_분해_실측=dict(국면=f"{P0_Q}→{END_Q}", 이익_몫_퍼센트=rd(DEC_REAL, 2), 범위_퍼센트=[rd(DEC_RANGE[0], 2), rd(DEC_RANGE[1], 2)],
                     시작별={s_: {c: rd(v, 2) for c, v in row.items()} for s_, row in COMBd.iterrows()}),
    고점_뒤_네_분기_이익={**AFTER, "분기": f"{END_Q}→{nq}"}, 한_분기={**QTR, "분기": f"{END_Q}→{nq}"},
    두_회사_몫={**TWO_SH, "국면": f"{P0_Q}→{END_Q}"}, 지난_하강기={**DOWN, "분기": f"{DN0}→{DN1}"},
    거래소_분모_비율=dict(분기=f"{RAT_W.index[0]}~{RAT_W.index[-1]}", 금융업_포함_범위=[rd(RAT_W.분모_나누기_금융업_포함.min(), 3), rd(RAT_W.분모_나누기_금융업_포함.max(), 3)],
                    분기별={str(qq): dict(분모_조=rd(r_.거래소_분모_조, 2), 읽은_달=r_.읽은_달, 공시_금융업_포함_조=rd(r_.공시_금융업_포함_조, 2), 비율=rd(r_.분모_나누기_금융업_포함, 3))
                            for qq, r_ in RAT_W.iterrows()}),
    written_utc=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")))
print("저장:", KN_PATH, "칸 「dart」 · t_dart_quarters.csv · t_dart_decomp.csv")

# %% [markdown]
# ### 대조 — v15 산출(`out/key_numbers.json`, 읽기만)과 탐색(`a3.log`)
# v15 산출이 있는 곳에서만 돈다. 산출 `out/peaks/diff_dart.csv`. v15 key_numbers에 없는 값은 v15가 같은 원자료로 남긴 표(`data/derived/s09_Q_.csv`, 읽기만)와 견준다.

# %%
V15K, V15Q = Path("out/key_numbers.json"), Path("data/derived/s09_Q_.csv")
if V15K.exists():
    kv = json.loads(V15K.read_text()); DIFD = []
    def addd(item, mine, src, ref, tol, note=""):
        d = None if mine is None or ref is None else round(float(mine) - float(ref), 6)
        DIFD.append(dict(항목=item, 이_노트북=None if mine is None else rd(mine, 4), 대조=src, 대조_값=ref, 차이=d, 허용=tol,
                         같음=d is not None and abs(d) <= tol + 1e-9, 비고=note))
    xm = kv["x_main"]; ov = kv["holdco"]["overlap_only"]["시작점별 반론 겹침"]
    addd("사후 분해 실측 이익 몫(%) 2024Q4→2026Q2", DEC_REAL, "v15 x_main 「이익 기여도(%) 시작 2024Q4」", xm["이익 기여도(%) 시작 2024Q4"], 0.05)
    addd("사후 분해 실측 이익 몫(%) — 그림 2 기준표", DEC_REAL, "v15 fig2_compare 「실현(양쪽 금융업 제외)」", kv["fig2_compare"]["실현(양쪽 금융업 제외)"], 0.05)
    for s_ in D_STARTS:
        for c in COMBd.columns: addd(f"사후 분해 {s_}→{END_Q} {c}(%)", COMBd.loc[s_, c], "v15 holdco.overlap_only 시작점별 반론 겹침", ov[s_][c], 0.05)
    addd("사후 분해 범위 최소(%)", DEC_RANGE[0], "v15 시작점별 반론 겹침 최소", min(v for d_ in ov.values() for v in d_.values()), 0.05)
    addd("사후 분해 범위 최대(%)", DEC_RANGE[1], "v15 시작점별 반론 겹침 최대", max(v for d_ in ov.values() for v in d_.values()), 0.05)
    br = kv["bridge"]
    addd("네 분기 순이익 금융업 제외 2024Q4(조)", Td.loc[P0_Q, "ttm"], "v15 bridge 시작", br["최근 4분기 이익(조, 금융업 제외)"]["시작"], 0.005)
    addd("네 분기 순이익 금융업 제외 2026Q2(조)", Td.loc[END_Q, "ttm"], "v15 bridge 끝", br["최근 4분기 이익(조, 금융업 제외)"]["끝"], 0.005)
    addd("네 분기 순이익 금융업 포함 2026Q2(조)", Td.loc[END_Q, "ttm_all"], "v15 bridge 비교 끝", br["비교: 최근 4분기 이익(조, 금융업 포함)"]["끝"], 0.005)
    addd("네 분기 순이익 금융업 포함 2024Q4(조)", Td.loc[P0_Q, "ttm_all"], "v15 bridge 비교 시작", br["비교: 최근 4분기 이익(조, 금융업 포함)"]["시작"], 0.005)
    addd("네 분기 순이익 금융업 제외 2026Q3(조)", Td.loc[nq, "ttm"], "v15 fix_ttm 2026Q3 「TTM 보정 뒤(조)」", kv["fix_ttm"][str(nq)]["TTM 보정 뒤(조)"], 0.005)
    addd("시가총액 금융업 제외 2024Q4(조)", Td.loc[P0_Q, "mcap_x"], "v15 bridge 시가총액 시작", br["시가총액(조, 금융업 제외)"]["시작"], 0.005)
    addd("시가총액 금융업 제외 2026Q2(조)", Td.loc[END_Q, "mcap_x"], "v15 bridge 시가총액 끝", br["시가총액(조, 금융업 제외)"]["끝"], 0.005)
    addd("두 회사 기여도(%) 2024Q4→2026Q2", TWO_SH["두_회사_기여도_퍼센트"], "v15 bridge 두 회사 기여도", br["최근 4분기 이익(조, 금융업 제외)"]["두 회사 기여도(%)"], 0.005)
    dt = kv["holdco"]["downturn_two"]
    addd("지난 하강기 두 회사 변화(%)", DOWN["두_회사_변화_퍼센트"], "v15 holdco.downturn_two", dt["두 회사 변화(%)"], 0.05)
    addd("지난 하강기 두 회사 2018Q1(조)", DOWN["두_회사_시작_조"], "v15 holdco.downturn_two", dt["두 회사 TTM 2018Q1(조)"], 0.05)
    addd("지난 하강기 두 회사 2020Q1(조)", DOWN["두_회사_끝_조"], "v15 holdco.downturn_two", dt["두 회사 TTM 2020Q1(조)"], 0.05)
    addd("지난 하강기 전체 변화(%)", DOWN["전체_변화_퍼센트"], "v15 holdco.downturn_two", dt["전체 변화(%)"], 0.05)
    for kk_, vv_ in kv["oi_sens"].items():                  # 영업이익 계열 확인(네 분기 합)
        s_, e_ = kk_.split("→")
        addd(f"영업이익 네 분기 합 {s_}(조)", QOd.loc[pd.Period(s_, "Q"), "ttm"], f"v15 oi_sens {kk_}", vv_["영업이익 TTM 시작(조)"], 0.05)
        addd(f"영업이익 네 분기 합 {e_}(조)", QOd.loc[pd.Period(e_, "Q"), "ttm"], f"v15 oi_sens {kk_}", vv_["끝(조)"], 0.05)
    for y_, v_ in kv["holdco"]["overlap_only"]["유효 비율"].items(): addd(f"지주회사 유효 비율 {y_}", DP["RATE"][int(y_)], "v15 holdco.overlap_only 유효 비율", v_, 0.00005)
    if V15Q.exists():
        vq = pd.read_csv(V15Q); vq.index = pd.PeriodIndex(vq.period, freq="Q")
        for c in ("ni", "ni_all", "ttm", "ttm_all", "two", "two_ttm"):
            dd = (Qd[c] - vq[c].reindex(Qd.index)).abs()
            addd(f"분기 표 {c} 전 분기 최대 |차이|(조)", dd.max(), "v15 data/derived/s09_Q_.csv", 0.0, 1e-6, f"{int(Qd[c].notna().sum())}분기")
        addd("네 분기 순이익 금융업 포함 2026Q3(조)", Td.loc[nq, "ttm_all"], "v15 s09_Q_.csv ttm_all", vq.loc[nq, "ttm_all"], 0.005)
        addd("3분기 순이익 직전 분기 대비(%)", QTR["순이익(금융업 제외)"]["직전_분기_대비_퍼센트"], "v15 s09_Q_.csv ni 2026Q3÷2026Q2", 100 * (vq.loc[nq, "ni"] / vq.loc[END_Q, "ni"] - 1), 0.005)
    addd("3분기 영업이익 직전 분기 대비(%)", QTR["영업이익(금융업 제외)"]["직전_분기_대비_퍼센트"], "v15 산출에 분기 영업이익 없음", None, 0,
         "대조 못 함 — 같은 영업이익 계열의 네 분기 합은 위 oi_sens 줄로 확인")
    a3 = SCR / "saeteul-explore-3" / "a3.log"
    if a3.exists():
        for ln in a3.read_text().splitlines():
            m = re.match(r"(\d{4}Q\d)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)$", ln)
            if m and pd.Period(m.group(1), "Q") in RAT_W.index:
                qq = pd.Period(m.group(1), "Q")
                addd(f"거래소 분모 {qq}(조)", RAT_W.loc[qq, "거래소_분모_조"], "a3.log(ECOS PER로 역산)", float(m.group(2)), 0.005, "이 노트북은 거래소 일별 파일의 월말 PER")
                addd(f"거래소 분모 ÷ 금융업 포함 {qq}", RAT_W.loc[qq, "분모_나누기_금융업_포함"], "a3.log", float(m.group(6)), 0.005)
    addd("거래소 분모 비율 — v15 지배 비율과 견줌(다른 길)", RAT_W.분모_나누기_금융업_포함.mean(), "v15 ctrl_ratio 2025(거래소 보도자료 비금융 지배/전체)", kv["ctrl_ratio"]["2025"], 0.01,
         "다른 정의 — 분모 이익이 지배주주 몫이면 이 비율 근처여야 한다는 확인(허용 0.01)")
    DIFDT = pd.DataFrame(DIFD); DIFDT.to_csv(OUTP / "diff_dart.csv", index=False)
    print(f"대조 {len(DIFDT)}개 · 같음 {int(DIFDT.같음.sum())} · 다름(대조 못 함 포함) {int((~DIFDT.같음).sum())}")
    with pd.option_context("display.max_colwidth", 70, "display.width", 250):
        print(DIFDT[~DIFDT.같음].to_string(index=False))
else:
    print("v15 산출이 없어 대조를 건너뜀")

# %% [markdown]
# ## 「성적표」 — 고점 다섯 × 지표 열
#
# 고스트덱 「측정·모형」 (1)·「백분위 기준(본셈)」·「흐름 지표의 시점」 줄대로. 앞 절 「세 값」의 고점일 시가총액(`mc_d`)·시가총액/GDP(`MCG_d`·`MCG`)·백분위 함수(`pct_month`·`pct_day`)를 쓴다(그래서 파일 뒤에 둠).
# - **열 지표**: 24개월 수익률(달력 24개월, 코스피 일별 지수) · 60일 실현 변동성(일별 로그 수익률 표준편차 × √252) · 시가총액/GDP · 배당수익률 · 거래소 PER · PBR(거래소 일별 파일) ·
#   거래대금(일평균, 석 달) · 개인 순매수(석 달 합) · 투자자예탁금 · 신용거래융자(유가증권) — 넷 다 **고점일 시가총액**에 견줌(%).
# - **흐름 지표의 시점**: 개인 순매수·거래대금은 월 자료로, 다섯 고점 모두 **고점 전에 끝난 달까지** 석 달(정한것 「이렇게 가정함」 거래대금 줄). 고점일까지 63영업일 거래대금은 2021·2026년만 곁 값(금융위원회 일별 거래대금이 2020년부터).
#   예탁금·신용융자는 고점일(또는 그 앞 마지막 날) 잔고.
# - **백분위(본셈, 월말 기준)**: 기록 첫 달부터 고점 **전 달** 말까지의 월말 값 + 고점일 값 하나. 흐름 지표의 월말 값 = 그 달까지 석 달 ÷ 그 달 말 시가총액.
#   **일별 기준**(곁): 일별 기록이 있는 지표만 — 기록 첫날부터 고점일까지. 월 자료뿐인 흐름 둘은 일별 칸을 비우고, 일별 기준 개수에는 월말 기준 값을 넣어 센다.
# - **㉠** 그때까지 백분위가 `문턱` 이상(배당수익률은 낮을수록 높은 백분위)이면 경고. **㉡** 그 고점 값이 2007·2021년 고점 값 이상(배당수익률은 이하 — 경고 쪽으로)인가, 열로.
# - **고점 확인**: 「종가 기록 경신 뒤 N% 넘게 내린 고점」을 다시 골라 정한 다섯 날짜와 같은지(다르면 멈춘다).

# %%
_gl = [l for l in gt.splitlines() if l.startswith("- 재는 것:")][0]
R_MON = int(re.search(r"(\d+)개월 수익률", _gl).group(1)); VOL_D = int(re.search(r"(\d+)일 실현 변동성", _gl).group(1))
FLOW_N = KNUM[re.search(r"개인 (\S) 달 순매수", _gl).group(1)]
_fl = [l for l in gt.splitlines() if l.startswith("- 흐름 지표의 시점:")][0]
TV_DAYS = int(re.search(r"고점일까지 (\d+)영업일", _fl).group(1))
FLOW_WIN_GHOST = {y: (f"{y0 or y}-{int(a):02d}", f"{y0 or y}-{int(b):02d}") for y, y0, a, b in re.findall(r"(\d{4})년 (?:(\d{4})년 )?(\d+)~(\d+)월", _fl)}
DROP_PCT = float(re.search(r"(\d+)% 넘게 내린 고점", PARAM_RAW["고점 다섯 날짜"][1]).group(1))
REF_PEAKS = list(re.search(r"㉡\((\d{4})·(\d{4})년 고점 값 이상\)", jt).groups())   # ㉡ 견줌 고점 — 정한것 창구 64 줄에서 읽음
PARAMS_S = dict(문턱=TH, 견줌_고점=REF_PEAKS, 수익률_개월=R_MON, 변동성_일=VOL_D, 흐름_달=FLOW_N, 거래대금_곁_영업일=TV_DAYS, 고점_내림_퍼센트=DROP_PCT,
                백분위_기준=PCT_BASIS, 백분위_기록_시작=HIST0, GDP_공표_시차_개월=GDP_LAG, 고점=[str(p.date()) for p in PEAKS])
print("성적표 — 정한 값:", PARAMS_S)

# 코스피 일별 지수(ECOS, 2000-01-04~) — 24개월 수익률·60일 변동성의 기록이 2005-01-03부터 차도록. 그 뒤 날은 거래소 파일 종가로 잇는다(고점 확인용).
S_NO_SHA0 = len(NO_SHA) if "NO_SHA" in dir() else 0
_e = pd.read_csv(raw2("ecos/kospi_daily.csv"), dtype={"TIME": str})
px = pd.Series(_e.VALUE.astype(float).values, index=pd.to_datetime(_e.TIME)).sort_index()
_pk_close = {str(p.year): (rd(px.get(p), 2), rd(k.종가[p], 2)) for p in PEAKS}
print("고점일 종가 ECOS / 거래소:", _pk_close)
assert all(a == b for a, b in _pk_close.values()), "고점일 종가가 ECOS와 거래소 파일에서 다르다"
DAY0 = k.index[0]
_base = px.index.searchsorted(px.index - pd.DateOffset(months=R_MON), side="right") - 1   # 달력 N개월 앞 그날 또는 앞 마지막 거래일
_ok = _base >= 0
r24_d = pd.Series(np.where(_ok, 100 * (px.values / px.values[np.clip(_base, 0, None)] - 1), np.nan), index=px.index).loc[DAY0:]
vol_d = (100 * np.log(px).diff().rolling(VOL_D).std() * np.sqrt(252)).loc[DAY0:]
assert px.index[_base[px.index.get_loc(pd.Timestamp("2005-01-03"))]] <= pd.Timestamp("2003-01-03")

# 월 자료: 일평균 거래대금(천원 → 조 원), 개인 순매수(백만원 → 조 원)
def ecos_m2(rel, div):
    s_ = pd.read_csv(raw2(rel), dtype={"TIME": str}); return pd.Series(s_.VALUE.astype(float).values / div, index=pd.PeriodIndex(s_.TIME, freq="M"))
tv_m = ecos_m2("ecos/kospi_tv_daily.csv", 1e9); ni_m = ecos_m2("ecos/net_indiv.csv", 1e6)
tv3 = tv_m.rolling(FLOW_N).mean(); ni3 = ni_m.rolling(FLOW_N).sum()

# 금융투자협회 FreeSIS 일별 잔고(백만원 → 조 원): 투자자예탁금(장내파생 거래예수금 제외), 신용거래융자 유가증권
def freesis_col(fn, head_rows, want):
    x_ = pd.read_excel(raw2(f"freesis/{fn}"), header=None)
    hdr = x_.iloc[:head_rows].ffill(axis=1).fillna("").astype(str).agg("".join).str.replace(r"\s+", "", regex=True)   # 합친 칸은 오른쪽으로 채움
    col = [c for c in x_.columns if all(w in hdr[c] for w in want)]; assert len(col) == 1, (fn, want, col)
    x_ = x_[x_[0].astype(str).str.match(r"^\d{4}/\d{2}/\d{2}$")]
    v_ = pd.to_numeric(x_[col[0]].astype(str).str.replace(",", ""), errors="coerce")
    return pd.Series(v_.values / 1e6, index=pd.to_datetime(x_[0], format="%Y/%m/%d")).sort_index().dropna()
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    dep = freesis_col("증시자금추이.xlsx", 3, ["투자자예탁금"])
    mar = freesis_col("신용공여잔고추이.xlsx", 4, ["신용거래융자", "유가증권"])
assert mar.index.equals(mar.index.unique()) and dep.index.is_unique

# 날마다·월말 계열(분모: 그날 시가총액 / 그 달 말 시가총액)
dep_d = 100 * dep.reindex(mc_d.index, method="ffill") / mc_d
mar_d = 100 * mar.reindex(mc_d.index, method="ffill") / mc_d
MEND = lambda s_: s_.groupby(s_.index.to_period("M")).last()
dep_m = 100 * MEND(dep).reindex(mc.index) / mc; mar_m = 100 * MEND(mar).reindex(mc.index) / mc
tv3_m = 100 * tv3.reindex(mc.index) / mc; ni3_m = 100 * ni3.reindex(mc.index) / mc

def last_done_month(d):
    """고점일까지 다 끝난 마지막 달(고점일이 그 달 마지막 거래일이면 그 달)."""
    p_ = d.to_period("M"); return p_ if km_day.get(p_) == d else p_ - 1

# 열 지표: 이름 → (일별 계열 또는 None, 월말 계열, 낮을수록 경고, 단위)
IND = {"24개월 수익률": (r24_d, MEND(r24_d), False, "%"), "60일 변동성": (vol_d, MEND(vol_d), False, "연 %"),
       "시가총액/GDP": (MCG_d, MCG, False, "%"), "배당수익률": (k.배당수익률, DY, True, "%"),
       "거래소 PER": (k.PER, PER, False, "배"), "PBR": (k.PBR, km["PBR"].loc[H0:], False, "배"),
       "거래대금/시가총액(석 달)": (None, tv3_m, False, "%"), "개인 순매수/시가총액(석 달)": (None, ni3_m, False, "%"),
       "예탁금/시가총액": (dep_d, dep_m, False, "%"), "신용융자/시가총액": (mar_d, mar_m, False, "%")}
IND = {nm.replace("석 달", f"{'한두석넉'[FLOW_N - 1]} 달") if FLOW_N != 3 else nm: v_ for nm, v_ in IND.items()}
GROUP = {"24개월 수익률": "가격", "60일 변동성": "가격", "시가총액/GDP": "가치", "배당수익률": "가치", "거래소 PER": "가치", "PBR": "가치",
         "거래대금/시가총액(석 달)": "과열과 빚", "개인 순매수/시가총액(석 달)": "과열과 빚", "예탁금/시가총액": "과열과 빚", "신용융자/시가총액": "과열과 빚"}
assert len(IND) == 10

SV, FLOWWIN, AMT = {}, {}, {}
for pk in PEAKS:
    t_ = str(pk.year); lf = last_done_month(pk); cap = float(mc_d[pk])
    FLOWWIN[t_] = (str(lf - FLOW_N + 1), str(lf))
    SV[t_] = {"24개월 수익률": float(r24_d[pk]), "60일 변동성": float(vol_d[pk]), "시가총액/GDP": float(MCG_d[pk]),
              "배당수익률": float(k.배당수익률[pk]), "거래소 PER": float(k.PER[pk]), "PBR": float(k.PBR[pk]),
              "거래대금/시가총액(석 달)": 100 * float(tv3[lf]) / cap, "개인 순매수/시가총액(석 달)": 100 * float(ni3[lf]) / cap,
              "예탁금/시가총액": float(dep_d[pk]), "신용융자/시가총액": float(mar_d[pk])}
    AMT[t_] = dict(고점일_시가총액_조=rd(cap, 1), 거래대금_석달_일평균_조=rd(tv3[lf], 2), 개인_석달_순매수_조=rd(ni3[lf], 2),
                   예탁금_조=rd(dep.loc[:pk].iloc[-1], 1), 예탁금_날=str(dep.loc[:pk].index[-1].date()),
                   신용융자_조=rd(mar.loc[:pk].iloc[-1], 1), 신용융자_날=str(mar.loc[:pk].index[-1].date()), 흐름_창=f"{FLOWWIN[t_][0]}~{FLOWWIN[t_][1]}")
# 흐름 창이 고스트덱에 적힌 달과 같은가
assert {t_: FLOWWIN[t_] for t_ in FLOWWIN} == FLOW_WIN_GHOST, (FLOWWIN, FLOW_WIN_GHOST)
print("흐름 창(고점 전에 끝난 달까지):", FLOWWIN, "= 고스트덱 글자와 같음")

srows = []
for pk in PEAKS:
    t_ = str(pk.year)
    for nm, (sd_, sm_, low, unit) in IND.items():
        v_ = SV[t_][nm]
        pm_ = pct_month(sm_, v_, pk, low)
        pdd = pct_day(sd_.loc[DAY0:], pk, low) if sd_ is not None else np.nan
        if sd_ is not None: assert abs(float(sd_[pk]) - v_) < 1e-12
        r_ = dict(고점=t_, 날=str(pk.date()), 묶음=GROUP[nm], 지표=nm, 단위=unit, 값=v_, 백분위_월말=pm_, 백분위_일별=pdd,
                  경고_월말=bool(pm_ >= TH), 경고_일별=bool((pdd if not np.isnan(pdd) else pm_) >= TH),
                  월말_기록_달=int(len(sm_.loc[H0: pk.to_period("M") - 1].dropna()) + 1))
        for ref in REF_PEAKS:
            rv = SV[ref][nm]; r_[f"㉡_{ref}_이상"] = None if ref == t_ else bool(v_ <= rv if low else v_ >= rv)
        srows.append(r_)
TS = pd.DataFrame(srows)
TS["㉡_둘_다"] = [None if r_.고점 in REF_PEAKS else bool(r_[f"㉡_{REF_PEAKS[0]}_이상"] and r_[f"㉡_{REF_PEAKS[1]}_이상"]) for _, r_ in TS.iterrows()]
TS.to_csv(OUTP / "t_score.csv", index=False)
NCOUNT = {b: TS.groupby("고점", sort=False)[f"경고_{b}"].sum().astype(int).to_dict() for b in ("월말", "일별")}
WARNED = {t_: TS[(TS.고점 == t_) & TS.경고_월말].지표.tolist() for t_ in NCOUNT["월말"]}
_w = TS.pivot(index="지표", columns="고점", values="값").reindex(IND.keys()).round(3)
_p = TS.pivot(index="지표", columns="고점", values="백분위_월말").reindex(IND.keys()).round(1)
_q = TS.pivot(index="지표", columns="고점", values="백분위_일별").reindex(IND.keys()).round(1)
print(pd.concat({"값": _w, "백분위 월말": _p, "백분위 일별": _q}, axis=1).swaplevel(axis=1).sort_index(axis=1, level=0, sort_remaining=False).to_string())
print(f"㉠ 경고 개수(문턱 {TH}) 월말 기준:", NCOUNT["월말"], "| 일별 기준:", NCOUNT["일별"])
for t_, l_ in WARNED.items(): print(f"   {t_} 경고: {l_}")
print("㉡ 2026 값이 2007·2021 고점 값 이상(경고 쪽):", TS[TS.고점 == str(PEAKS[-1].year)].set_index("지표")[["㉡_2007_이상", "㉡_2021_이상", "㉡_둘_다"]].to_dict("index"))
print("금액(조 원):", AMT)

# %%
# 곁: 고점일까지 63영업일 거래대금(금융위원회 일별, 2020~) — 2021·2026만
_f = pd.read_csv(raw2("fsc/idx_kospi.csv"), dtype=str); _f = _f[_f.idxNm == "코스피"].drop_duplicates("basDt")
ftv = pd.Series(_f.trPrc.astype(float).values / 1e12, index=pd.to_datetime(_f.basDt)).sort_index()
TV63 = {}
for pk in PEAKS:
    h_ = ftv.loc[:pk]
    if len(h_) < TV_DAYS or h_.index[0] > pk - pd.Timedelta(days=TV_DAYS * 2): continue
    assert h_.index[-1] == pk
    v_ = 100 * h_.iloc[-TV_DAYS:].mean() / float(mc_d[pk])
    TV63[str(pk.year)] = dict(값=rd(v_, 3), 일평균_조=rd(h_.iloc[-TV_DAYS:].mean(), 2), 첫날=str(h_.index[-TV_DAYS].date()),
                              백분위_월_석달_기록에=rd(pct_month(tv3_m, v_, pk), 1))
print(f"곁 거래대금 고점일까지 {TV_DAYS}영업일 ÷ 고점일 시가총액:", TV63)

# %%
# 고점 확인 — 「종가 기록 경신 뒤 DROP_PCT% 넘게 내린 고점」(기록은 일별 지수 첫날부터, 고점은 기록 첫 달 이후만)
cl = pd.concat([px, k.종가[k.index > px.index[-1]]])
runmax = cl.cummax(); at = cl.index.to_series().where(cl >= runmax).ffill()       # 그날까지 기록 최고 종가와 그 날
dd_ = cl / runmax - 1
hit = at[dd_ < -DROP_PCT / 100]
RULE_PEAKS = [pd.Timestamp(x) for x in pd.unique(hit.values) if pd.Timestamp(x) >= pd.Period(HIST0, "M").start_time]
print(f"규칙(기록 경신 뒤 {DROP_PCT:g}% 넘게 내림)으로 고른 고점({cl.index[0].date()}~{cl.index[-1].date()} 종가, {HIST0} 뒤):", [str(x.date()) for x in RULE_PEAKS])
print("   고점마다 그 뒤 처음 문턱을 넘은 날·가장 깊은 내림:",
      {str(p.date()): (str(hit[hit == p].index[0].date()), rd(100 * dd_[at == p].min(), 1)) for p in RULE_PEAKS})
assert RULE_PEAKS == PEAKS, f"규칙으로 고른 고점이 정한 다섯과 다르다 — 멈추고 창구: {RULE_PEAKS}"

# %%
# 주장 4·5·7 버리는 결과 판정(고스트덱 주장 칸)
T26 = str(PEAKS[-1].year); n26 = NCOUNT["월말"][T26]; n26d = NCOUNT["일별"][T26]
S26 = TS[TS.고점 == T26].set_index("지표"); S21 = TS[TS.고점 == "2021"].set_index("지표")
FL = [nm for nm in IND if GROUP[nm] == "과열과 빚"]; IND_NI = [nm for nm in FL if nm.startswith("개인")][0]
other3 = [nm for nm in FL if nm != IND_NI]
mcg_prev = [rd(SV[t_]["시가총액/GDP"], 1) for t_ in SV if t_ != T26]
mcg_rec = bool(MCG_d.loc[DAY0:PEAKS[-1]].max() == MCG_d[PEAKS[-1]])
JUDGE_S = {
 "4": ("나옴" if min(n26, n26d) <= 4 else ("숫자만 고쳐 씀" if min(n26, n26d) <= 6 else "안 나옴"),
       f"2026 경고 {n26}/{len(IND)}(월말 기준)·{n26d}/{len(IND)}(일별 기준) — 넷 이하면 나옴, 다섯·여섯이면 숫자만 | 다른 고점(월말): "
       + ", ".join(f"{t_} {n}" for t_, n in NCOUNT["월말"].items() if t_ != T26) + f" | 2026 경고 지표: {WARNED[T26]}"),
 "5": ("나옴" if S26.loc[IND_NI, "백분위_월말"] < TH else "안 나옴",
       f"개인 석 달 순매수/고점일 시가총액 {S26.loc[IND_NI, '값']:.3f}%·백분위 {S26.loc[IND_NI, '백분위_월말']:.1f}(창 {AMT[T26]['흐름_창']}, 90 아래면 나옴) | "
       f"나머지 셋 경고: {[nm for nm in other3 if S26.loc[nm, '경고_월말']]} | 2021 고점 값 아래: "
       + ", ".join(f"{nm} {S26.loc[nm, '값']:.3f} < {S21.loc[nm, '값']:.3f} {'예' if S26.loc[nm, '값'] < S21.loc[nm, '값'] else '아니오'}" for nm in other3)),
 "7": ("나옴" if S26.loc["거래소 PER", "백분위_일별"] < TH else "안 나옴",
       f"{PEAKS[-1].date()} 거래소 일별 PER {S26.loc['거래소 PER', '값']:.2f}배, 그날까지 일별 백분위 {S26.loc['거래소 PER', '백분위_일별']:.1f}(월말 기준 {S26.loc['거래소 PER', '백분위_월말']:.1f}) | "
       f"2007 {SV['2007']['거래소 PER']:.2f}배 {TS[(TS.고점 == '2007') & (TS.지표 == '거래소 PER')].백분위_일별.iloc[0]:.1f}/{TS[(TS.고점 == '2007') & (TS.지표 == '거래소 PER')].백분위_월말.iloc[0]:.1f} | "
       f"시가총액/GDP 2026 고점일 {SV[T26]['시가총액/GDP']:.1f}%(기록 첫날부터 그날까지 최고: {mcg_rec}), 앞선 고점 {min(mcg_prev)}~{max(mcg_prev)}%"),
}
for c, (v_, why) in JUDGE_S.items(): print(f"주장 {c} 버리는 결과: {v_} — {why}")

# %%
# key_numbers.json — 이 절의 칸 「scorecard」
kn_update("scorecard", dict(
    params=PARAMS_S, inputs_sha256={k_: v_ for k_, v_ in INPUTS.items() if k_.startswith(("ecos/", "freesis/", "fsc/idx", "krx/"))},
    manifest_sha_없음=NO_SHA[S_NO_SHA0:], src_sha256=sha("peaks_src.py"),
    지표=list(IND.keys()),
    고점={t_: {nm: dict(값=rd(SV[t_][nm], 3), 백분위_월말=rd(TS[(TS.고점 == t_) & (TS.지표 == nm)].백분위_월말.iloc[0], 1),
                        백분위_일별=rd(TS[(TS.고점 == t_) & (TS.지표 == nm)].백분위_일별.iloc[0], 1),
                        경고=bool(TS[(TS.고점 == t_) & (TS.지표 == nm)].경고_월말.iloc[0])) for nm in IND} for t_ in SV},
    경고_개수=NCOUNT["월말"], 경고_개수_일별=NCOUNT["일별"], 경고_지표=WARNED,
    **{"㉡_2026": {nm: dict(**{f"{ref}_이상": S26.loc[nm, f"㉡_{ref}_이상"] for ref in REF_PEAKS}, 둘_다=S26.loc[nm, "㉡_둘_다"]) for nm in IND}},
    금액=AMT, 흐름_창=FLOWWIN, 거래대금_63영업일_곁=TV63,
    시가총액GDP_2026_기록_최고=mcg_rec, 시가총액GDP_앞선_고점_범위=[min(mcg_prev), max(mcg_prev)],
    고점_확인=dict(규칙=f"종가 기록 경신 뒤 {DROP_PCT:g}% 넘게 내린 고점", 고른_날=[str(x.date()) for x in RULE_PEAKS], 같음=RULE_PEAKS == PEAKS),
    판정={c: dict(결과=v_, 근거=why) for c, (v_, why) in JUDGE_S.items()},
    written_utc=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")))
print("저장:", KN_PATH, "칸 「scorecard」 · t_score.csv")

# %% [markdown]
# ### 대조 — 탐색값(`a12`·`a14`·`a21`)과 일 「결론 셈 먼저 다른 길로」(`saeteul-recheck`)
# 그 파일들이 있는 곳에서만 돈다. 산출 `out/peaks/diff_score.csv`. 탐색은 정의가 달라(고점 달 말 값 환산·504영업일·6월 포함 흐름·직전 분기 GDP) 차이가 나는 것이 맞다 — 비고 칸에 적는다.
# `a12`는 그 로그의 정의(월말 시가총액 분모)를 이 노트북 자료로 다시 내어 견준다(재현).

# %%
need_s = [EX4 / "a12.log", EX4 / "a14.log", EX4 / "a21.log", RCK / "t_score.csv", RCK / "recheck_out.json"]
if all(p.exists() for p in need_s):
    DIFS = []
    def adds(item, mine, src, ref, tol, note=""):
        if mine is None or ref is None or (isinstance(mine, float) and np.isnan(mine)):
            d_ = None; same = mine is None and ref is None
        else:
            d_ = round(float(mine) - float(ref), 6); same = abs(d_) <= tol + 1e-9
        DIFS.append(dict(항목=item, 이_노트북=None if mine is None else rd(mine, 4), 대조=src, 대조_값=ref, 차이=d_, 허용=tol, 같음=same, 비고=note))
    g_ = lambda t_, nm, c: TS[(TS.고점 == t_) & (TS.지표 == nm)][c].iloc[0]
    # recheck t_score.csv — 같은 정의, 다른 코드
    RNM = {"24개월 수익률": "24개월 수익률", "60일 변동성": "60일 변동성", "시총/GDP": "시가총액/GDP", "배당수익률": "배당수익률", "거래소 PER": "거래소 PER", "PBR": "PBR",
           "거래대금/시총(석 달)": "거래대금/시가총액(석 달)", "개인 순매수/시총(석 달)": "개인 순매수/시가총액(석 달)", "예탁금/시총": "예탁금/시가총액", "신용융자/시총": "신용융자/시가총액"}
    rs = pd.read_csv(RCK / "t_score.csv", dtype={"고점": str})
    for r_ in rs.itertuples():
        nm = RNM[r_.지표]; t_ = r_.고점
        n_gdp = "recheck는 직전 분기 GDP, 이 노트북은 분기 끝 뒤 석 달째부터(정한것 「이렇게 가정함」)" if nm == "시가총액/GDP" else ""
        adds(f"recheck {t_} {nm} 값", g_(t_, nm, "값"), "recheck t_score.csv", r_.값, 0.0005 if abs(r_.값) < 10 else 0.005, n_gdp)
        adds(f"recheck {t_} {nm} 백분위 월말", g_(t_, nm, "백분위_월말"), "recheck t_score.csv", r_.백분위_월말, 0.05, n_gdp)
        if nm in ("거래대금/시가총액(석 달)", "개인 순매수/시가총액(석 달)"):
            adds(f"recheck {t_} {nm} 백분위 일별", g_(t_, nm, "백분위_일별"), "recheck t_score.csv", None, 0,
                 f"이 노트북은 월 자료뿐인 흐름 지표의 일별 칸을 비움(recheck는 그 달까지 월 기록 {r_.백분위_일별})")
        else:
            adds(f"recheck {t_} {nm} 백분위 일별", g_(t_, nm, "백분위_일별"), "recheck t_score.csv", r_.백분위_일별, 0.05, n_gdp)
    ro = json.loads((RCK / "recheck_out.json").read_text())
    for t_, c_ in ro["count"].items():
        adds(f"recheck {t_} 경고 개수 월말", NCOUNT["월말"][t_], "recheck_out.json", c_["월말"], 0)
        adds(f"recheck {t_} 경고 개수 일별", NCOUNT["일별"][t_], "recheck_out.json", c_["일별"], 0)
    adds("recheck 규칙으로 고른 고점", ", ".join(str(x.date()) for x in RULE_PEAKS) == ", ".join(ro["rule_peaks"]), "recheck_out.json", True, 0, ", ".join(ro["rule_peaks"]))
    # a21 — PBR(값 둘째 자리, 백분위 정수로 반올림해 적힌 로그)
    for ln in (EX4 / "a21.log").read_text().splitlines():
        m_ = re.match(r"(\d{4}) 고점 (\S+) 종가 ([\d.]+) PBR ([\d.]+) \(백분위 일별 (\d+) · 월말 기록\+그날 (\d+)\)", ln)
        if m_:
            t_ = m_.group(1)
            adds(f"a21 {t_} PBR(배)", g_(t_, "PBR", "값"), "a21.log", float(m_.group(4)), 0.005)
            adds(f"a21 {t_} PBR 백분위 일별", g_(t_, "PBR", "백분위_일별"), "a21.log", float(m_.group(5)), 0.5, "로그는 정수로 반올림")
            adds(f"a21 {t_} PBR 백분위 월말", g_(t_, "PBR", "백분위_월말"), "a21.log", float(m_.group(6)), 0.5, "로그는 정수로 반올림")
    # a14 — 탐색 성적표(아홉 지표, PBR 없음)
    ANM = {"24개월 수익률(%": ("24개월 수익률", "탐색은 504영업일, 이 노트북은 달력 24개월"), "60일 변동성(연 ": ("60일 변동성", "같은 정의(일별 기록)"),
           "시총/GDP(%)": ("시가총액/GDP", "탐색은 고점 달 말 시가총액 환산·직전 분기 GDP·고점 달 말까지 기록"), "배당수익률(-,%)": ("배당수익률", "탐색은 월말 값 환산·고점 달 말까지 기록"),
           "거래소 PER": ("거래소 PER", "탐색은 월말 값 환산·고점 달 말까지 기록"), "거래대금/시총(%)": ("거래대금/시가총액(석 달)", "탐색은 고점 달 한 달 ÷ 고점 달 말 시가총액"),
           "개인 3개월 순매수": ("개인 순매수/시가총액(석 달)", "탐색은 고점 달까지 석 달 ÷ 고점 달 말 시가총액"), "예탁금/시총(%)": ("예탁금/시가총액", "탐색은 고점 달 말 시가총액 환산 분모"),
           "신용융자/시총(%)": ("신용융자/시가총액", "탐색은 고점 달 말 시가총액 환산 분모")}
    for ln in (EX4 / "a14.log").read_text().splitlines():
        m_ = re.match(r"(\d{4}) 경고 (\d+) \{(.*)\}$", ln)
        if m_:
            t_ = m_.group(1)
            adds(f"a14 {t_} 경고 개수(아홉 지표)", int(TS[(TS.고점 == t_) & (TS.지표 != "PBR")].경고_월말.sum()), "a14.log", int(m_.group(2)), 0, "PBR 뺀 아홉으로 셈 — 정의 차이는 아래 줄들")
            for key, val in re.findall(r"'([^']+)': np\.float64\(([\d.]+)\)", m_.group(3)):
                nm, note = ANM[key]
                col = "백분위_일별" if nm in ("24개월 수익률", "60일 변동성") else "백분위_월말"     # a14는 이 둘만 일별 기록에 견줌
                adds(f"a14 {t_} {nm} 백분위({col[4:]})", g_(t_, nm, col), "a14.log", float(val), 0.05, note)
    # a12 — 2026 흐름 둘, a12의 정의를 이 노트북 자료로 재현 + 이 노트북 본 정의와 견줌
    P6 = PEAKS[-1].to_period("M")
    for ln in (EX4 / "a12.log").read_text().splitlines():
        m_ = re.match(r"(개인 3개월 순매수/시총|거래대금/시총) \| 6월\(월말 시총 분모\) ([\d.]+) 백분위 ([\d.]+) \| 6월\(고점일 시총 분모\) ([\d.]+) 백분위 ([\d.]+) \| 5월까지 끊음 ([\d.]+) 백분위 ([\d.]+)", ln)
        if m_:
            ser = ni3_m if m_.group(1).startswith("개인") else tv3_m; nm = "개인 순매수/시가총액(석 달)" if m_.group(1).startswith("개인") else "거래대금/시가총액(석 달)"
            if m_.group(1).startswith("거래대금"): ser = 100 * tv_m.reindex(mc.index) / mc     # a12의 거래대금은 그 달 한 달 일평균
            for lab, P_, gv, gp in (("6월(월말 시총 분모)", P6, 2, 3), ("5월까지 끊음", P6 - 1, 6, 7)):
                v_ = float(ser[P_]); h_ = ser.loc[H0:P_].dropna()
                adds(f"a12 재현 2026 {m_.group(1)} {lab} 값", v_, "a12.log", float(m_.group(gv)), 0.0005, "a12 정의(그 달 말 시가총액 분모)를 이 노트북 자료로")
                adds(f"a12 재현 2026 {m_.group(1)} {lab} 백분위", pct_of(h_.values, v_), "a12.log", float(m_.group(gp)), 0.05, "같은 정의 재현")
            adds(f"a12 2026 {nm} — 이 노트북 본 정의", g_(T26, nm, "값"), "a12.log 「5월까지 끊음」", float(m_.group(6)), 0.0005,
                 f"본 정의는 창 {AMT[T26]['흐름_창']} ÷ 고점일 시가총액(백분위 {g_(T26, nm, '백분위_월말'):.1f})" + ("" if nm.startswith("개인") else ", a12는 5월 한 달 ÷ 5월 말 시가총액"))
    DIFST = pd.DataFrame(DIFS); DIFST.to_csv(OUTP / "diff_score.csv", index=False)
    print(f"대조 {len(DIFST)}개 · 같음 {int(DIFST.같음.sum())} · 다름 {int((~DIFST.같음).sum())}")
    with pd.option_context("display.max_colwidth", 80, "display.width", 260, "display.max_rows", 300):
        print(DIFST[~DIFST.같음].to_string(index=False))
else:
    print("탐색·대조 파일이 없어 대조를 건너뜀:", [str(p) for p in need_s if not p.exists()])

# %% [markdown]
# ## 「흔들기」 — 정한 값을 바꾸면 경고 개수·2×2 순서·회귀 부호가 어떻게 바뀌나
#
# 흔드는 값은 고스트덱 일 「흔들어 본 표」 줄 글자에서 읽는다(문턱·가름·본셈 시작·백분위 기준·사후 분해 창). 본셈 값(정한것 「같이 쓰는 계산」)은 그대로 두고
# 다른 값은 이 표에만 싣는다(고스트덱 「하면 안 되는 것」). 산출 `out/peaks/t_sens.csv`(긴 꼴: 한 줄 = 설정 하나 × 대상 하나 × 항목 하나, 쓰지 않는 설정 칸은 「해당 없음」).
# - **경고 개수**(성적표 열 지표 × 고점 다섯, 주장 4): 문턱 × 백분위 기준(일별 기록이 없는 흐름 둘은 일별 기준에서도 월말 값) × 흐름 창(보탠 칸 — 고점 전에 끝난 달까지(본) / 고점 달까지: 고점 뒤 날이 든다, 탐색 `a12_may.py`가 견준 것).
# - **함께 경고**(주장 6, 보탠 칸): 고점마다 배당수익률·이익/GDP 백분위가 함께 문턱 이상인가 — 문턱 × 백분위 기준.
# - **2×2**(주장 11): 가름(그때까지 중앙값 / 그때까지 삼분위 — 백분위 3분의 2 이상이 높음, 3분의 1 이하가 낮음, 가운데 달은 뺌) × 본셈 시작 × 백분위 기준
#   (보탠 칸 — 일별: 그 달 마지막 거래일까지의 일별 기록 안에서 그날 값의 순위). 본셈 끝은 그대로이고, 곁 끝(`SIDE_END`) 한 줄을 보탠다(탐색 `a16_cut.py`가 견준 것).
# - **회귀**(주장 12): 본셈 시작(+ 곁 끝) — 세 식(혼자·혼자·함께), Newey-West 시차 `NW_LAG`.
# - **경고 달 평균·겹친 달**(주장 10, 반론 ②, 보탠 칸): 값마다 문턱 × 본셈 시작(+ 곁 끝).
# - **사후 분해**(주장 9): 창 — 앞 절 `t_decomp.csv` 값 그대로.

# %%
_sr = [l for l in gt.splitlines() if l.startswith("| 흔들어 본 표 |")]
assert len(_sr) == 1, "고스트덱 일 표에 「흔들어 본 표」 줄이 하나여야 한다"
_sr = _sr[0].split("|")[2]                                            # 「끝난 모습」 칸
SN_TH = [int(x) for x in re.search(r"문턱 ([\d·]+)", _sr).group(1).split("·")]
SN_SPLIT = re.search(r"가름 ([^,\s]+)", _sr).group(1).split("·")
SN_START = [int(x) for x in re.search(r"본셈 시작 ([\d·]+)", _sr).group(1).split("·")]
SN_BASIS = re.search(r"백분위 ([^,\s]+)", _sr).group(1).split("·")
SN_DEC = [int(x) for x in re.search(r"사후 분해 창 ([\d·]+)", _sr).group(1).split("·")]
assert TH in SN_TH and int(W0[:4]) in SN_START and PCT_BASIS in SN_BASIS and DEC_MAIN in SN_DEC and set(SN_DEC) == set(DEC_WINS)
assert SN_SPLIT[0] == "중앙값" and SPLIT == 50 and set(SN_BASIS) == {"월말", "일별"}, (SN_SPLIT, SPLIT, SN_BASIS)   # 본셈 가름 50 = 중앙값
SPLIT_MAIN = SN_SPLIT[0]
FLOW_MODES = ["고점 전에 끝난 달까지", "고점 달까지"]; FLOW_MAIN = FLOW_MODES[0]                # 보탠 칸(본 = 고스트덱 「흐름 지표의 시점」)
NA = "해당 없음"
SN_WIN = {f"{y}{W0[4:]}~{W1}": pd.period_range(f"{y}{W0[4:]}", W1, freq="M") for y in SN_START}
SN_WIN[f"곁 {W0}~{SIDE_END}"] = WS
WIN_MAIN = f"{W0}~{W1}"; assert SN_WIN[WIN_MAIN].equals(W)
assert all(f24.reindex(w_).notna().all() for w_ in SN_WIN.values())
PARAMS_SN = dict(문턱=SN_TH, 가름=SN_SPLIT, 본셈_시작=SN_START, 백분위_기준=SN_BASIS, 사후_분해_창=SN_DEC, 흐름_창=FLOW_MODES,
                 본_설정=dict(문턱=TH, 가름=SPLIT_MAIN, 본셈=WIN_MAIN, 백분위_기준=PCT_BASIS, 사후_분해_창=DEC_MAIN, 흐름_창=FLOW_MAIN),
                 삼분위_경계=[round(100 / 3, 4), round(200 / 3, 4)], 본셈_창={k_: f"{w_[0]}~{w_[-1]}({len(w_)}달)" for k_, w_ in SN_WIN.items()})
print("흔들기 — 고스트덱 줄에서 읽은 값:", PARAMS_SN)

SROWS = []
def srow(묶음, 대상, 항목, 값, 문턱=NA, 백분위_기준=NA, 흐름_창=NA, 가름=NA, 본셈=NA, 사후_분해_창=NA):
    SROWS.append(dict(묶음=묶음, 문턱=문턱, 백분위_기준=백분위_기준, 흐름_창=흐름_창, 가름=가름, 본셈=본셈, 사후_분해_창=사후_분해_창, 대상=대상, 항목=항목, 값=값))

# %%
# (1) 경고 개수 — 문턱 × 백분위 기준 × 흐름 창
FLOW_IND = {"거래대금/시가총액(석 달)": (tv3, tv3_m), "개인 순매수/시가총액(석 달)": (ni3, ni3_m)}
assert set(FLOW_IND) == {nm for nm in IND if nm.startswith(("거래대금", "개인"))}
SN_PCT = {}                                                             # (고점, 지표, 기준, 흐름 창) → 백분위
FLOW_ALT = {}
for pk in PEAKS:
    t_ = str(pk.year); cap = float(mc_d[pk])
    for fm in FLOW_MODES:
        lf = last_done_month(pk) if fm == FLOW_MAIN else pk.to_period("M")
        for nm in IND:
            for b in SN_BASIS:
                if nm in FLOW_IND:
                    s3, sm_ = FLOW_IND[nm]; v_ = 100 * float(s3[lf]) / cap
                    p_ = pct_month(sm_, v_, pk)                               # 흐름 둘은 두 기준 다 월말 기록
                    if fm != FLOW_MAIN: FLOW_ALT[(t_, nm)] = dict(창=f"{lf - FLOW_N + 1}~{lf}", 값=rd(v_, 3), 백분위=rd(p_, 1))
                else:
                    r_ = TS[(TS.고점 == t_) & (TS.지표 == nm)].iloc[0]
                    p_ = r_[f"백분위_{b}"] if not (b == "일별" and np.isnan(r_["백분위_일별"])) else r_["백분위_월말"]
                SN_PCT[(t_, nm, b, fm)] = float(p_)
# 본 흐름 창 백분위가 성적표와 같은가
for (t_, nm, b, fm), p_ in SN_PCT.items():
    if fm == FLOW_MAIN and nm in FLOW_IND: assert abs(p_ - TS[(TS.고점 == t_) & (TS.지표 == nm)].백분위_월말.iloc[0]) < 1e-9
SN_COUNT = {}
for th in SN_TH:
    for b in SN_BASIS:
        for fm in FLOW_MODES:
            for pk in PEAKS:
                t_ = str(pk.year); w_ = [nm for nm in IND if SN_PCT[(t_, nm, b, fm)] >= th]
                SN_COUNT[(th, b, fm, t_)] = (len(w_), w_)
                srow("경고 개수", t_, f"경고 개수(열 {len(IND)} 가운데)", len(w_), 문턱=th, 백분위_기준=b, 흐름_창=fm)
                srow("경고 개수", t_, "경고 지표", "·".join(w_) if w_ else "없음", 문턱=th, 백분위_기준=b, 흐름_창=fm)
for b in SN_BASIS:
    assert {t_: SN_COUNT[(TH, b, FLOW_MAIN, t_)][0] for t_ in NCOUNT[b]} == NCOUNT[b], b           # 본 설정 = 성적표 절
print("곁 흐름 창(고점 달까지):", {f"{t_} {nm[:4]}": v_ for (t_, nm), v_ in FLOW_ALT.items()})
_cg = pd.DataFrame([dict(문턱=th, 기준=b, 흐름_창=fm, **{t_: SN_COUNT[(th, b, fm, t_)][0] for t_ in NCOUNT["월말"]})
                    for th in SN_TH for b in SN_BASIS for fm in FLOW_MODES])
print("경고 개수(열 지표):"); print(_cg.to_string(index=False))

# (1b) 함께 경고 — 배당수익률·이익/GDP(앞 절 「세 값」 고점일 백분위)
SN_BOTH = {}
for th in SN_TH:
    for b in SN_BASIS:
        bo = [t_ for t_ in PKV if PKV[t_][f"배당수익률_백분위_{b}"] >= th and PKV[t_][f"이익/GDP_백분위_{b}"] >= th]
        SN_BOTH[(th, b)] = bo
        srow("함께 경고", "고점 다섯", "배당수익률·이익/GDP 함께 경고인 고점", "·".join(bo) if bo else "없음", 문턱=th, 백분위_기준=b)
print("배당수익률·이익/GDP 함께 경고인 고점:", {f"{th}·{b}": v_ for (th, b), v_ in SN_BOTH.items()})

# %%
# (2) 2×2 — 가름 × 본셈 × 백분위 기준
def day_pct_month_end(sd, low):
    """그 달 마지막 거래일까지의 일별 기록 안에서 그날 값의 백분위(같은 값은 아래로 셈)."""
    sd = sd.loc[DAY0:].dropna(); v = sd.values; pos = pd.Series(np.arange(len(sd)), index=sd.index)
    last = pos.groupby(sd.index.to_period("M")).last()
    return pd.Series({p: 100 * (np.mean(v[:i + 1] >= v[i]) if low else np.mean(v[:i + 1] <= v[i])) for p, i in last.items()})
def day_pct_month_end_sorted(sd, low):  # 다른 길: 정렬한 앞 기록에서 searchsorted로 셈
    sd = sd.loc[DAY0:].dropna(); v = sd.values; pos = pd.Series(np.arange(len(sd)), index=sd.index)
    out = {}
    for p, i in pos.groupby(sd.index.to_period("M")).last().items():
        h = np.sort(v[:i + 1]); x = v[i]
        out[p] = 100 * ((len(h) - np.searchsorted(h, x, side="left")) if low else np.searchsorted(h, x, side="right")) / len(h)
    return pd.Series(out)
pDYd = day_pct_month_end(k.배당수익률, True); pEGd = day_pct_month_end(EG_d, False)
for a_, f_, s_, lw in ((pDYd, day_pct_month_end_sorted, k.배당수익률, True), (pEGd, day_pct_month_end_sorted, EG_d, False)):
    assert (a_ - f_(s_, lw)).abs().max() < 1e-9
# 월말 기준 다른 길: pandas expanding rank(method="max")
_alt = lambda x, low: 100 * ((-x) if low else x).dropna().expanding().rank(method="max", pct=True)
assert (pDY - _alt(DY, True)).abs().max() < 1e-9 and (pEG - _alt(EG, False)).abs().max() < 1e-9
SN_P = {"월말": (pDY, pEG), "일별": (pDYd, pEGd)}
assert all(SN_P["일별"][0].reindex(w_).notna().all() and SN_P["일별"][1].reindex(w_).notna().all() for w_ in SN_WIN.values())
def tbt(win, pa, pb, split):
    hi = (lambda x: x >= SPLIT) if split == SPLIT_MAIN else (lambda x: x >= 200 / 3)
    lo = (lambda x: x < SPLIT) if split == SPLIT_MAIN else (lambda x: x <= 100 / 3)
    out = {}
    for nm, a, b in CELLS:
        c = [p for p in win if (hi(pa[p]) if a else lo(pa[p])) and (hi(pb[p]) if b else lo(pb[p]))]
        out[nm] = (len(c), float(f24[c].mean()) if c else np.nan)
    return out
SN_22 = {}
for sp in SN_SPLIT:
    for wl, win in SN_WIN.items():
        for b in SN_BASIS:
            r_ = tbt(win, *SN_P[b], sp); SN_22[(sp, wl, b)] = r_
            ok = {nm: v_ for nm, v_ in r_.items() if v_[0] > 0}
            order = sorted(ok, key=lambda nm: ok[nm][1]); low_ = order[0] if order else "없음"
            for nm, (n_, m_) in r_.items():
                srow("2×2", nm, "달 수", n_, 가름=sp, 본셈=wl, 백분위_기준=b)
                srow("2×2", nm, "뒤 24개월 평균(%)", rd(m_, 2) if n_ else "달 없음", 가름=sp, 본셈=wl, 백분위_기준=b)
            srow("2×2", "네 칸", "순서(낮은 쪽부터)", " < ".join(order) + ("" if len(order) == 4 else f" (달 없는 칸: {[nm for nm in r_ if nm not in ok]})"), 가름=sp, 본셈=wl, 백분위_기준=b)
            srow("2×2", "네 칸", "가장 낮은 칸", low_, 가름=sp, 본셈=wl, 백분위_기준=b)
            srow("2×2", "네 칸", "가름에 든 달(본셈 달 가운데)", f"{sum(v_[0] for v_ in r_.values())}/{len(win)}", 가름=sp, 본셈=wl, 백분위_기준=b)
# 본 설정 = 앞 절 T22
for nm, (n_, m_) in SN_22[(SPLIT_MAIN, WIN_MAIN, PCT_BASIS)].items():
    assert n_ == int(T22m.loc[nm, "달수"]) and rd(m_, 4) == T22m.loc[nm, "뒤24개월_평균"], nm
for nm, (n_, m_) in SN_22[(SPLIT_MAIN, f"곁 {W0}~{SIDE_END}", PCT_BASIS)].items():
    assert n_ == int(T22s.loc[nm, "달수"]) and rd(m_, 4) == T22s.loc[nm, "뒤24개월_평균"], nm
_tg = pd.DataFrame([dict(가름=sp, 본셈=wl, 기준=b, **{nm: f"{rd(m_, 1)}({n_})" for nm, (n_, m_) in r_.items()},
                         가장_낮음=min((nm for nm in r_ if r_[nm][0] > 0), key=lambda nm: r_[nm][1])) for (sp, wl, b), r_ in SN_22.items()])
print("2×2 — 뒤 24개월 평균 %(달 수):"); print(_tg.to_string(index=False))

# %%
# (3) 회귀 — 본셈 시작(+ 곁 끝). 다른 길: 바틀렛 가중 행렬을 통째로 만들어 S = Zᵀ K Z, 계수는 lstsq
def ols_nw_kernel(y, X, L):
    X = np.column_stack([np.ones(len(y)), X]); n = len(y)
    b = np.linalg.lstsq(X, y, rcond=None)[0]; u = y - X @ b; Z = X * u[:, None]
    lag = np.abs(np.subtract.outer(np.arange(n), np.arange(n))); K = np.where(lag <= L, 1 - lag / (L + 1), 0.0)
    A = np.linalg.pinv(X.T @ X); V = A @ (Z.T @ K @ Z) @ A
    return b, np.sqrt(np.diag(V))
SN_REG, SN_RN = {}, {}; REG_COLS = [m_ for m_, role in MODELS if role == "본"]
for wl, win in SN_WIN.items():
    D = REG.reindex(win).dropna(); assert len(D) == len(win)
    for cols in REG_COLS:
        b, se, r2, n = ols_nw(D.r.values, D[cols].values, NW_LAG)
        b2, se2 = ols_nw_kernel(D.r.values, D[cols].values, NW_LAG)
        assert np.allclose(b, b2, atol=1e-8) and np.allclose(se, se2, atol=1e-8), (wl, cols)
        f = " + ".join(cols); SN_REG[(wl, f)] = {c: (float(b[i]), float(b[i] / se[i])) for i, c in enumerate(cols, start=1)}; SN_RN[(wl, f)] = (float(r2), n)
        for i, c in enumerate(cols, start=1):
            srow("회귀", f, f"{c} 계수", rd(b[i], 3), 본셈=wl); srow("회귀", f, f"{c} t", rd(b[i] / se[i], 3), 본셈=wl)
            srow("회귀", f, f"{c} 부호", "+" if b[i] > 0 else "−", 본셈=wl)
        srow("회귀", f, "R2", rd(r2, 3), 본셈=wl); srow("회귀", f, "관측", n, 본셈=wl)
for (wl, f), d_ in SN_REG.items():                     # 본 설정·곁 = 앞 절 t_reg
    lab = f"본셈 {W0}~{W1}" if wl == WIN_MAIN else (f"곁 {W0}~{SIDE_END}" if wl.startswith("곁") else None)
    if lab:
        for v_, (bb, tt) in d_.items():
            rr = TREG[(TREG.창 == lab) & (TREG.식 == f) & (TREG.변수 == v_)].iloc[0]; assert rd(bb, 3) == rr.계수 and rd(tt, 3) == rr.t, (wl, f, v_)
REG.loc[min(w_[0] for w_ in SN_WIN.values()): max(w_[-1] for w_ in SN_WIN.values())].assign(달=lambda d: d.index.astype(str)).to_csv(OUTP / "reg_panel_sens.csv", index=False)
print("회귀 — 계수(t):")
for (wl, f), d_ in SN_REG.items(): print(f"  {wl:<22} {f:<14}", " · ".join(f"{v_} {bb:+.2f}(t {tt:+.2f})" for v_, (bb, tt) in d_.items()), f"R2 {SN_RN[(wl, f)][0]:.3f} n {SN_RN[(wl, f)][1]}")

# %%
# (4) 경고 달 평균·겹친 달 — 값마다 문턱 × 본셈(+ 곁 끝). 반론 ②의 「달 평균」과 「곁 끝을 넣으면 PER 경고 뒤가 뒤집힌다」
SN_WM, SN_OV = {}, {}
for th in SN_TH:
    for wl, win in SN_WIN.items():
        hi_ = {}
        for nm, s_ in PCT.items():
            hw = [p for p in win if s_.get(p, 0) >= th]; ow = [p for p in win if p in s_.index and s_[p] < th]; hi_[nm] = set(hw)
            m1 = float(f24[hw].mean()) if hw else np.nan; m0 = float(f24[ow].mean())
            SN_WM[(th, wl, nm)] = (len(hw), m1, len(ow), m0)
            srow("경고 달 평균", nm, "경고 달 수", len(hw), 문턱=th, 본셈=wl)
            srow("경고 달 평균", nm, "경고 달 뒤 24개월 평균(%)", rd(m1, 2) if hw else "경고 달 없음", 문턱=th, 본셈=wl)
            srow("경고 달 평균", nm, "그 밖 달 뒤 24개월 평균(%)", rd(m0, 2), 문턱=th, 본셈=wl)
        for a_, b_ in (("배당수익률", "이익/GDP"), ("거래소 PER", "이익/GDP"), ("거래소 PER", "배당수익률")):
            ov = sorted(hi_[a_] & hi_[b_]); SN_OV[(th, wl, f"{a_}·{b_}")] = ov
            srow("겹친 달", f"{a_}·{b_}", "같은 달 경고 달 수", len(ov), 문턱=th, 본셈=wl)
            srow("겹친 달", f"{a_}·{b_}", "같은 달 경고 달", "·".join(map(str, ov)) if ov else "없음", 문턱=th, 본셈=wl)
for nm in PCT:                                               # 본 설정 = 앞 절 EPSUM·OV
    n1, m1, n0, m0 = SN_WM[(TH, WIN_MAIN, nm)]; e_ = EPSUM[nm]
    assert n1 == e_["창_안_경고_달"] and rd(m1, 2) == e_["경고_달_뒤24개월_평균"] and n0 == e_["그_밖_달"] and rd(m0, 2) == e_["그_밖_뒤24개월_평균"], nm
for kk, v_ in OV.items(): assert [str(p) for p in SN_OV[(TH, WIN_MAIN, kk)]] == v_, kk
print("경고 달 뒤 24개월 평균 %(경고 달 수) | 그 밖:")
for (th, wl, nm), (n1, m1, n0, m0) in SN_WM.items(): print(f"  문턱 {th} {wl:<22} {nm:<6} {rd(m1, 1)}({n1}) | {rd(m0, 1)}({n0})")
print("같은 달 경고(겹친 달 수):", {f"{th} {wl} {kk}": len(v_) for (th, wl, kk), v_ in SN_OV.items() if v_})

# (5) 사후 분해 — 창(앞 절 TDEC)
for r_ in TDEC.itertuples():
    srow("사후 분해", r_.고점, "이익 몫(%)", rd(r_.이익_몫_퍼센트, 1), 사후_분해_창=r_.창); srow("사후 분해", r_.고점, "끌어올린 쪽", r_.끌어올린_쪽, 사후_분해_창=r_.창)
print("사후 분해 이익 몫 %(끌어올린 쪽):", {f"{r_.고점} {r_.창}개월": f"{r_.이익_몫_퍼센트:.1f}({r_.끌어올린_쪽})" for r_ in TDEC.itertuples()})

# %%
# t_sens.csv — 본 설정 값과 견줘 바뀐 칸 표시
TSN = pd.DataFrame(SROWS)
MAIN = dict(문턱=TH, 백분위_기준=PCT_BASIS, 흐름_창=FLOW_MAIN, 가름=SPLIT_MAIN, 본셈=WIN_MAIN, 사후_분해_창=DEC_MAIN)
DIMS = list(MAIN)
def _is_main(r_): return all(r_[d] == NA or r_[d] == MAIN[d] for d in DIMS)
TSN["본_설정"] = TSN.apply(_is_main, axis=1)
_mv = {(r_.묶음, r_.대상, r_.항목): r_.값 for r_ in TSN[TSN.본_설정].itertuples()}
TSN["본_설정_값"] = [_mv[(r_.묶음, r_.대상, r_.항목)] for r_ in TSN.itertuples()]
TSN["바뀜"] = [str(a_) != str(b_) for a_, b_ in zip(TSN.값, TSN.본_설정_값)]
assert not TSN.isna().any().any() and not (TSN.astype(str) == "").any().any(), "빈 칸이 있다"
assert TSN.groupby(["묶음", "대상", "항목"]).본_설정.sum().eq(1).all()          # 항목마다 본 설정 줄이 하나
TSN.to_csv(OUTP / "t_sens.csv", index=False)
print("t_sens.csv:", len(TSN), "줄 · 빈 칸 0 · 묶음별 줄 수", TSN.groupby("묶음", sort=False).size().to_dict(), "· 바뀐 칸", int(TSN.바뀜.sum()))

# %%
# 주장 4·11·12 버리는 결과가 나온 칸(고스트덱 일 확인 방법) — 그 밖 주장(6·9·10)은 알림 줄로만
T26 = str(PEAKS[-1].year)
c4 = [(th, b, fm, SN_COUNT[(th, b, fm, T26)][0]) for th in SN_TH for b in SN_BASIS for fm in FLOW_MODES if SN_COUNT[(th, b, fm, T26)][0] <= 4]
c11 = [(sp, wl, b, min((nm for nm in r_ if r_[nm][0] > 0), key=lambda nm: r_[nm][1])) for (sp, wl, b), r_ in SN_22.items()
       if r_["둘 다 높음"][0] == 0 or min((nm for nm in r_ if r_[nm][0] > 0), key=lambda nm: r_[nm][1]) != "둘 다 높음"]
c12 = [(wl, f, v_, rd(bb, 2), rd(tt, 2)) for (wl, f), d_ in SN_REG.items() for v_, (bb, tt) in d_.items()
       if (v_ == "logDY" and bb <= 0) or (v_ == "EGDP" and f == "logDY + EGDP" and abs(tt) > 2)]
n26 = sorted({SN_COUNT[(th, b, fm, T26)][0] for th in SN_TH for b in SN_BASIS for fm in FLOW_MODES})
JUDGE_SN = {
 "4": ("나옴" if c4 else "안 나옴", f"2026 경고 개수가 넷 이하인 칸: {c4 or '없음'} | 2026 개수 범위 {n26[0]}~{n26[-1]}(칸 {len(SN_TH) * len(SN_BASIS) * len(FLOW_MODES)}개) | 문턱별(월말·본 흐름 창): "
       + ", ".join(f"{th} {SN_COUNT[(th, PCT_BASIS, FLOW_MAIN, T26)][0]}" for th in SN_TH)),
 "11": ("나옴" if c11 else "안 나옴", f"「둘 다 높음」이 가장 낮지 않은(또는 달 없는) 칸: {c11 or '없음'} | 2×2 칸 {len(SN_22)}개 · 「둘 다 높음」 평균 범위 "
        f"{rd(min(r_['둘 다 높음'][1] for r_ in SN_22.values()), 1)}~{rd(max(r_['둘 다 높음'][1] for r_ in SN_22.values()), 1)}%, 달 수 {min(r_['둘 다 높음'][0] for r_ in SN_22.values())}~{max(r_['둘 다 높음'][0] for r_ in SN_22.values())}"),
 "12": ("나옴" if c12 else "안 나옴", f"로그 배당수익률 계수 ≤ 0 또는 함께 넣은 식 이익/GDP |t| > 2인 칸: {c12 or '없음'} | 함께 넣은 식: "
        + " · ".join(f"{wl} logDY {SN_REG[(wl, 'logDY + EGDP')]['logDY'][0]:+.2f}(t {SN_REG[(wl, 'logDY + EGDP')]['logDY'][1]:+.2f}) EGDP t {SN_REG[(wl, 'logDY + EGDP')]['EGDP'][1]:+.2f}" for wl in SN_WIN)),
}
NOTE_SN = {
 "6": f"배당수익률·이익/GDP 함께 경고인 고점: {{{', '.join(f'{th}·{b}: {v_}' for (th, b), v_ in SN_BOTH.items())}}} (주장 6 판정은 문턱 {TH}에서만 — 알림)",
 "9": "사후 분해 끌어올린 쪽이 창에 따라 바뀐 고점: " + str([t_ for t_ in TDEC.고점.unique() if TDEC[TDEC.고점 == t_].끌어올린_쪽.nunique() > 1] or "없음"),
 "10": "배당수익률·이익/GDP 같은 달 경고가 생긴 칸: " + str([(th, wl, len(v_)) for (th, wl, kk), v_ in SN_OV.items() if kk == "배당수익률·이익/GDP" and v_] or "없음"),
}
for c, (v_, why) in JUDGE_SN.items(): print(f"주장 {c} 버리는 결과(흔들기 칸): {v_} — {why}")
for c, why in NOTE_SN.items(): print(f"알림 주장 {c}: {why}")
# 반론 ②·⑥ 문장 대조용 사실(판정은 사람이 함)
print("반론 ⑥ — 경고 개수 범위(칸 전부):", {t_: f"{min(SN_COUNT[(th, b, fm, t_)][0] for th in SN_TH for b in SN_BASIS for fm in FLOW_MODES)}~"
                                           f"{max(SN_COUNT[(th, b, fm, t_)][0] for th in SN_TH for b in SN_BASIS for fm in FLOW_MODES)}" for t_ in NCOUNT["월말"]})
print("반론 ② — 거래소 PER 경고 달 뒤 24개월 평균(본셈 끝 → 곁 끝):", {th: f"{rd(SN_WM[(th, WIN_MAIN, '거래소 PER')][1], 1)}% → {rd(SN_WM[(th, f'곁 {W0}~{SIDE_END}', '거래소 PER')][1], 1)}%" for th in SN_TH})

# %%
# key_numbers.json — 이 절의 칸 「sensitivity」
kn_update("sensitivity", dict(
    params=PARAMS_SN, src_sha256=sha("peaks_src.py"),
    경고_개수={f"{th}|{b}|{fm}": {t_: SN_COUNT[(th, b, fm, t_)][0] for t_ in NCOUNT["월말"]} for th in SN_TH for b in SN_BASIS for fm in FLOW_MODES},
    경고_지표_2026={f"{th}|{b}|{fm}": SN_COUNT[(th, b, fm, T26)][1] for th in SN_TH for b in SN_BASIS for fm in FLOW_MODES},
    흐름_고점_달까지=FLOW_ALT and {f"{t_} {nm}": v_ for (t_, nm), v_ in FLOW_ALT.items()},
    함께_경고={f"{th}|{b}": v_ for (th, b), v_ in SN_BOTH.items()},
    t2x2={f"{sp}|{wl}|{b}": {nm: dict(달수=n_, 뒤24개월_평균=rd(m_, 2)) for nm, (n_, m_) in r_.items()} for (sp, wl, b), r_ in SN_22.items()},
    회귀={f"{wl}|{f}": {v_: dict(계수=rd(bb, 3), t=rd(tt, 3)) for v_, (bb, tt) in d_.items()} | {"R2": rd(SN_RN[(wl, f)][0], 3), "n": SN_RN[(wl, f)][1]} for (wl, f), d_ in SN_REG.items()},
    경고_달_평균={f"{th}|{wl}|{nm}": dict(경고_달=n1, 평균=rd(m1, 2), 그_밖_달=n0, 그_밖_평균=rd(m0, 2)) for (th, wl, nm), (n1, m1, n0, m0) in SN_WM.items()},
    겹친_달={f"{th}|{wl}|{kk}": [str(p) for p in v_] for (th, wl, kk), v_ in SN_OV.items()},
    판정={c: dict(결과=v_, 근거=why) for c, (v_, why) in JUDGE_SN.items()}, 알림=NOTE_SN,
    written_utc=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")))
print("저장:", KN_PATH, "칸 「sensitivity」 · t_sens.csv · reg_panel_sens.csv")

# %% [markdown]
# ### 대조 — 탐색값(`a12`·`a16`)과 일 「결론 셈 먼저 다른 길로」(`saeteul-recheck`)
# 그 파일들이 있는 곳에서만 돈다. 산출 `out/peaks/diff_sens.csv`. 탐색·recheck 본 판정은 이익/GDP 분모가 직전 분기 GDP라 이익/GDP가 든 값은 차이가 나는 것이 맞다 — 비고 칸에 적는다.

# %%
need_sn = [EX4 / "a12.log", EX4 / "a16.log", RCK / "recheck.log", RCK / "t_score.csv"]
if all(p.exists() for p in need_sn):
    DIFN = []
    def addn(item, mine, src, ref, tol, note=""):
        if isinstance(ref, str) or isinstance(mine, str):
            d_ = None; same = str(mine) == str(ref)
        else:
            d_ = round(float(mine) - float(ref), 6); same = abs(d_) <= tol + 1e-9
        DIFN.append(dict(항목=item, 이_노트북=mine if isinstance(mine, str) else rd(mine, 4), 대조=src, 대조_값=ref, 차이=d_, 허용=tol, 같음=same, 비고=note))
    # recheck 「GDP 늦춘 정의」 2×2 — 같은 정의, 다른 코드(그때까지 중앙값·그때까지 삼분위, 2010~2022, 월말)
    for ln in (RCK / "recheck.log").read_text().splitlines():
        m_ = re.match(r"\s+\[GDP 늦춘 정의 · 그때까지 (중앙값|삼분위)\] (.*)  →", ln)
        if m_:
            sp = m_.group(1); r_ = SN_22[(sp, WIN_MAIN, "월말")]
            for a_, b_, v_, n_ in re.findall(r"주가 수준 (높음|낮음) · 이익/GDP (높음|낮음): ([-\d.]+)% \((\d+)\)", m_.group(2)):
                c = [nm for nm, x_, y_ in CELLS if x_ == (a_ == "높음") and y_ == (b_ == "높음")][0]
                addn(f"recheck 2×2(GDP 늦춘, 그때까지 {sp}) {c} 평균(%)", r_[c][1], "recheck.log 곁", float(v_), 0.05)
                addn(f"recheck 2×2(GDP 늦춘, 그때까지 {sp}) {c} 달 수", r_[c][0], "recheck.log 곁", int(n_), 0)
    # recheck t_score.csv 백분위로 문턱마다 다시 센 개수(본 흐름 창) — 다른 코드
    rs = pd.read_csv(RCK / "t_score.csv", dtype={"고점": str})
    for th in SN_TH:
        for b in SN_BASIS:
            for t_ in NCOUNT["월말"]:
                rn = int((rs[rs.고점 == t_][f"백분위_{b}"] >= th).sum())
                addn(f"recheck t_score 백분위로 센 {t_} 경고 개수 문턱 {th} {b}", SN_COUNT[(th, b, FLOW_MAIN, t_)][0], "recheck t_score.csv", rn, 0,
                     "recheck 시총/GDP는 직전 분기 GDP, 흐름 둘 일별 칸은 월 기록")
    # a16 — 경고 달 평균(2010~2022·2010~2024-06, 문턱 90)
    for ln in (EX4 / "a16.log").read_text().splitlines():
        m_ = re.match(r"(\S+) (\S+) (거래소 PER|이익/GDP\(그날\)) 경고 달 (\d+) 뒤24 ([-\d.]+) \| 그 밖 (\d+) ([-\d.]+)", ln)
        if m_:
            a_, b_, nm = m_.group(1), m_.group(2), "거래소 PER" if m_.group(3) == "거래소 PER" else "이익/GDP"
            wl = WIN_MAIN if b_ == W1 else f"곁 {W0}~{SIDE_END}"; n1, m1, n0, m0 = SN_WM[(TH, wl, nm)]
            note = "a16은 직전 분기 GDP(이익/GDP)" if nm == "이익/GDP" else ""
            addn(f"a16 {a_}~{b_} {nm} 경고 달", n1, "a16.log", int(m_.group(4)), 0, note); addn(f"a16 {a_}~{b_} {nm} 경고 달 뒤24(%)", m1, "a16.log", float(m_.group(5)), 0.05, note)
            addn(f"a16 {a_}~{b_} {nm} 그 밖 달", n0, "a16.log", int(m_.group(6)), 0, note); addn(f"a16 {a_}~{b_} {nm} 그 밖 뒤24(%)", m0, "a16.log", float(m_.group(7)), 0.05, note)
    # a12 — 2026 개인 석 달 순매수 고점 달까지(6월 포함) ÷ 고점일 시가총액
    for ln in (EX4 / "a12.log").read_text().splitlines():
        m_ = re.match(r"개인 3개월 순매수/시총 \| .*\| 6월\(고점일 시총 분모\) ([\d.]+) 백분위 ([\d.]+)", ln)
        if m_:
            fa = FLOW_ALT[(T26, "개인 순매수/시가총액(석 달)")]
            addn("a12 2026 개인 석 달 순매수(고점 달까지) ÷ 고점일 시가총액 값", fa["값"], "a12.log", float(m_.group(1)), 0.0005,
                 "a12 고점일 시가총액 = 6월 말 ÷ (6월 말 지수/고점일 지수), 이 노트북 = 5월 말 나눗수 × 고점일 종가")
            addn("a12 2026 개인 석 달 순매수(고점 달까지) 백분위", fa["백분위"], "a12.log", float(m_.group(2)), 0.05,
                 "a12 기록은 6월 말 값까지(그 달 말 시가총액 분모), 이 노트북은 고점 전 달 말까지 + 그 값")
    DIFNT = pd.DataFrame(DIFN); DIFNT.to_csv(OUTP / "diff_sens.csv", index=False)
    print(f"대조 {len(DIFNT)}개 · 같음 {int(DIFNT.같음.sum())} · 다름 {int((~DIFNT.같음).sum())}")
    with pd.option_context("display.max_colwidth", 80, "display.width", 260, "display.max_rows", 300):
        print(DIFNT[~DIFNT.같음].to_string(index=False))
else:
    print("탐색·대조 파일이 없어 대조를 건너뜀:", [str(p) for p in need_sn if not p.exists()])

# %% [markdown]
# ## 그림 다섯
#
# 고스트덱 일 「그림 다섯」 줄대로: 그림 0 지수와 고점 다섯 · 그림 1 히트맵(고점 × 지표 열, 백분위) · 그림 2 배당수익률·이익/GDP 시계열과 고점 ·
# 그림 3 거래소 PER 분모 이익 계단 · 그림 4 두 칸(왼쪽 두 값 산점도와 중앙값 선, 기록 밖 2026년 6월 점 / 오른쪽 네 칸의 뒤 24개월 평균 막대 — 2026년은 막대에 찍지 않음).
# 제목의 숫자와 낱말(몇 개·어느 해·가장 낮은 칸)은 앞 절 값에서 만든다 — 손으로 적지 않는다. 문장 틀만 고정이고, 값이 틀과 맞지 않으면 assert로 멈춘다.
# 산출 `out/peaks/fig0_index.png`·`fig1_heatmap.png`·`fig2_dy_eg.png`·`fig3_per_denominator.png`·`fig4_lamont.png`, key_numbers 칸 「figures」.

# %%
import sys
import matplotlib
if "ipykernel" not in sys.modules: matplotlib.use("Agg")          # 스크립트로 돌 때는 창을 띄우지 않는다
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle
for f_ in sorted(Path("fonts").glob("*.ttf")): font_manager.fontManager.addfont(str(f_))
plt.rcParams.update({"font.family": "NanumGothic", "axes.unicode_minus": False, "axes.formatter.use_mathtext": False,
                     "figure.dpi": 110, "savefig.dpi": 200})
# 이 폴더 fonts/의 나눔고딕만 쓴다 — 시스템에 같은 이름 글꼴(.ttc)이 있으면 그것을 목록에서 빼서, 어느 컴퓨터에서든 같은 글꼴로 그린다
FONT_DIR = str(Path("fonts").resolve())
font_manager.fontManager.ttflist = [f_ for f_ in font_manager.fontManager.ttflist if not (f_.name == "NanumGothic" and not str(Path(f_.fname).resolve()).startswith(FONT_DIR))]
if hasattr(font_manager.fontManager, "_findfont_cached"): font_manager.fontManager._findfont_cached.cache_clear()
FONT_USED = str(Path(font_manager.findfont("NanumGothic", fallback_to_default=False)).resolve())
assert FONT_USED.startswith(FONT_DIR), f"한글 글꼴을 fonts/에서 못 찾았다: {FONT_USED}"
INK, MUTED, GRID = "#1f2328", "#59636e", "#d8dee4"
RED, ORANGE, BLUE, GRAY, GREEN = "#c0392b", "#d9730d", "#2f6fdf", "#8c959f", "#2e8b57"
def style(ax, grid_axis="y"):
    for s_ in ("top", "right"): ax.spines[s_].set_visible(False)
    ax.spines["left"].set_color(GRID); ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=MUTED, labelsize=8.5)
    if grid_axis: ax.grid(axis=grid_axis, color=GRID, lw=0.6)
    ax.set_axisbelow(True)
KOR_N = {v_: k_ for k_, v_ in KNUM.items()}                         # 1→한, 3→석, 4→넉
fmt0 = lambda v_: f"{v_:,.0f}"
pct_s = lambda v_, n=1: f"{v_:+.{n}f}"                          # 나눔고딕에 U+2212(−)가 없어 ASCII 빼기표를 쓴다
from decimal import Decimal, ROUND_HALF_UP
half_up = lambda v_, n: str(Decimal(repr(round(float(v_), 9))).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP))   # 그림 이름표는 사사오입(숫자 대조 12-03: 중앙값 1.405)
FIGS = {}
import textwrap
BOK_STYLE = True   # 레퍼런스(한국은행 이슈노트) 표기: 그림 제목·주·자료는 보고서 본문에 두고 그림 안에는 넣지 않는다(2026-12-04)
def foot(fig, text, size=6.4, width=None):
    """그림 아래 각주(출처 줄 등) — 그림 폭에 맞춰 줄을 나누고, 쓴 높이(그림 비율)를 돌려준다. BOK_STYLE이면 그리지 않고 글만 기록에 남긴다."""
    if BOK_STYLE:
        print("그림 주·자료(본문으로 옮김):", text.replace("\n", " / ")); return 0.0
    w_in = fig.get_size_inches()[0]; width = width or int(w_in * 15.5 * 6.4 / size)
    lines = [ln for para in text.split("\n") for ln in textwrap.wrap(para, width)]
    fig.text(0.01, 0.01, "\n".join(lines), fontsize=size, color=MUTED, linespacing=1.35, va="bottom")
    return (len(lines) * size * 1.35 + 6) / 72 / fig.get_size_inches()[1]
def dot(x):
    """그림에 보이는 날짜를 레퍼런스(한은 이슈노트) 표기로: 2026-06-22 → 2026.6.22, 2010-01 → 2010.1 (값은 그대로)"""
    return re.sub(r"(?<![\d.])(\d{4})-(\d{2})(?:-(\d{2}))?(?![\d])", lambda m: f"{m.group(1)}.{int(m.group(2))}" + (f".{int(m.group(3))}" if m.group(3) else ""), str(x))
def save(fig, name, title):
    p_ = OUTP / name; fig.savefig(p_, metadata={"Software": None})
    if "ipykernel" in sys.modules: plt.show()
    plt.close(fig)
    FIGS[name] = dict(제목=title, sha256=sha(p_)); print("저장:", p_, "|", title)
SRC_KRX = "한국거래소 정보데이터시스템 [11007] 개별지수 코스피(일별 종가·PER·PBR·배당수익률)"
SRC_ECOS_IDX = "한국은행 ECOS 802Y001 코스피 일별 지수"
SRC_ECOS_M = "한국은행 ECOS 901Y014 코스피 시가총액(월)"
SRC_GDP = "한국은행 ECOS 200Y109 명목 GDP(분기, 원계열)"

# %%
# 그림 0 — 코스피 일별 종가와 고점 다섯. 끝 날(고점 뒤 하락을 재는 날)은 정한것 「이렇게 가정함」 「끝 날은 …」 줄에서 읽는다.
_el = [l for l in jt.splitlines() if "끝 날은" in l and "종가" in l]
assert len(_el) == 1, "정한것.md 에 고점 뒤 끝 날 줄이 하나여야 한다"
_m0 = re.search(r"끝 날은 .*?(\d+)월 (\d+)일 종가", _el[0])
pk26 = PEAKS[-1]; END_D = pd.Timestamp(year=pk26.year, month=int(_m0.group(1)), day=int(_m0.group(2)))
idx = cl.loc[DAY0:]
assert END_D in idx.index, END_D
start_d = idx.loc[:f"{pk26.year - 2}-12-31"].index[-1]                 # 고점 앞 해의 앞 해 말(2024년 말) 마지막 거래일
v_s, v_p, v_e = float(idx[start_d]), float(idx[pk26]), float(idx[END_D])
mult = v_p / v_s; drop = 100 * (v_e / v_p - 1); n_mon = round((END_D - pk26).days / 30.4375)
years = (pk26 - start_d).days / 365.25
yr_word = "1년 6개월" if abs(years - 1.5) < 0.25 else f"{years:.1f}년"
FIG0 = dict(시작일=str(start_d.date()), 시작=rd(v_s, 2), 고점일=str(pk26.date()), 고점=rd(v_p, 2), 배=rd(mult, 2), 끝날=str(END_D.date()), 끝=rd(v_e, 2),
            내림_퍼센트=rd(drop, 1), 달=n_mon, 자료=f"{idx.index[0].date()}~{idx.index[-1].date()}", ECOS_끝=str(px.index[-1].date()))
print("그림 0 값:", FIG0)
title0 = (f"코스피는 {start_d.year}년 말 {fmt0(v_s)}에서 {pk26.year}년 {pk26.month}월 {pk26.day}일 {fmt0(v_p)}까지 {yr_word} 만에 {mult:.1f}배가 되었다가\n"
          f"{n_mon}개월 만에 {abs(drop):.0f}% 하락하였다({END_D.month}월 {END_D.day}일 {fmt0(v_e)})")
fig, ax = plt.subplots(figsize=(8.4, 4.4)); style(ax)
ax.plot(idx.index, idx.values, color=INK, lw=0.8)
for p_ in PEAKS:
    ax.scatter([p_], [idx[p_]], color=RED, s=22, zorder=3)
    ax.annotate(f"{dot(p_.date())}\n{fmt0(idx[p_])}", (p_, idx[p_]), textcoords="offset points", xytext=(-4 if p_ == pk26 else 0, 7), ha="right" if p_ == pk26 else "center",
                va="bottom", fontsize=7.4, color=INK)
for d_, lab in ((start_d, f"{start_d.year}년 말\n{fmt0(v_s)}"), (END_D, f"{END_D.month}월 {END_D.day}일\n{fmt0(v_e)} ({pct_s(drop, 0)}%)")):
    ax.scatter([d_], [idx[d_]], color=BLUE, s=18, zorder=3)
    ax.annotate(lab, (d_, idx[d_]), textcoords="offset points", xytext=(-4, -10) if d_ == start_d else (6, -2), ha="right" if d_ == start_d else "left",
                va="top", fontsize=7.4, color=BLUE)
ax.set_ylabel("코스피 지수(1980년 1월 4일 = 100, 종가)", color=MUTED, fontsize=8.5)
ax.set_xlabel("날짜(일별)", color=MUTED, fontsize=8.5)
ax.set_ylim(0, v_p * 1.15); ax.set_xlim(idx.index[0], idx.index[-1] + pd.Timedelta(days=200))
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v_, _: fmt0(v_)))
if not BOK_STYLE: ax.set_title(title0, fontsize=10, color=INK, loc="left")
h_ = foot(fig, f"빨간 점: 5개 고점(종가 기록 경신 후 {DROP_PCT:g}% 넘게 하락한 고점), 파란 점: 상승 전({start_d.date()})과 고점 후 {n_mon}개월 시점({END_D.date()}, 이후 선은 {idx.index[-1].date()}까지). "
              f"자료: {SRC_ECOS_IDX}({idx.index[0].date()}~{px.index[-1].date()}), 이후 {idx.index[-1].date()}까지 {SRC_KRX.split('(')[0]} 종가.")
fig.tight_layout(rect=(0, h_, 1, 1)); save(fig, "fig0_index.png", title0.replace("\n", " "))

# %%
# 그림 1 — 성적표 히트맵: 고점 다섯 × 지표 열, 그때까지 백분위(월말 기준). 경고(문턱 이상) 칸은 굵은 테두리.
PK_T = [str(p.year) for p in PEAKS]
HM = TS.pivot(index="지표", columns="고점", values="백분위_월말").reindex(index=list(IND.keys()), columns=PK_T)
HV = TS.pivot(index="지표", columns="고점", values="값").reindex(index=list(IND.keys()), columns=PK_T)
HW = TS.pivot(index="지표", columns="고점", values="경고_월말").reindex(index=list(IND.keys()), columns=PK_T).astype(bool)
assert HW.sum().astype(int).to_dict() == NCOUNT["월말"]
nw = NCOUNT["월말"]; T26 = PK_T[-1]
title1 = (f"{T26}년 6월 고점은 지표 {len(IND)}개 중 {nw[T26]}개가 경고였다\n— "
          + ", ".join(f"{t_}년 {nw[t_]}개" for t_ in PK_T[:-1]))
UNIT = {nm: v_[3] for nm, v_ in IND.items()}
vfmt = lambda nm, v_: (f"{v_:.2f}" if UNIT[nm] in ("배",) or nm == "배당수익률" else (f"{v_:.0f}" if abs(v_) >= 100 else f"{v_:.1f}" if abs(v_) >= 10 else f"{v_:.2f}"))
fig, ax = plt.subplots(figsize=(8.4, 6.0))
im = ax.imshow(HM.values, cmap="YlOrRd", vmin=0, vmax=100, aspect="auto")
for i, nm in enumerate(HM.index):
    for j, t_ in enumerate(PK_T):
        pv, vv, ww = HM.loc[nm, t_], HV.loc[nm, t_], HW.loc[nm, t_]
        ax.text(j, i - 0.13, f"{pv:.0f}", ha="center", va="center", fontsize=9.5, fontweight="bold" if ww else "normal", color="white" if pv >= 60 else INK)
        ax.text(j, i + 0.25, f"{vfmt(nm, vv)} {UNIT[nm]}", ha="center", va="center", fontsize=6.6, color="white" if pv >= 60 else INK)
        if ww: ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, ec=INK, lw=2.0))
ax.set_xticks(range(len(PK_T))); ax.set_xticklabels([f"{dot(p.date())}\n경고 {nw[str(p.year)]}/{len(IND)}" for p in PEAKS], fontsize=8.3, color=INK)
SHOW = {nm: (nm.replace("거래대금/시가총액(", "하루 평균 거래대금(").replace(")", ")/시가총액") if nm.startswith("거래대금")
            else nm.replace("개인 순매수/시가총액(", "개인 순매수 합(").replace(")", ")/시가총액") if nm.startswith("개인") else nm).replace("석 달", "3개월") for nm in HM.index}   # 제출 직전 감사 5번: 분자가 하루 평균인지 석 달 합인지
ax.set_yticks(range(len(HM.index))); GROUP_SHOW = {"가격": "가격", "가치": "밸류에이션", "과열과 빚": "수급·신용"}   # 그림에 보이는 묶음 이름(업계 말) — 안쪽 이름은 그대로
ax.set_yticklabels([f"{SHOW[nm]} [{GROUP_SHOW[GROUP[nm]]}]" for nm in HM.index], fontsize=8.3, color=INK)
ax.tick_params(length=0); ax.xaxis.tick_top()
for s_ in ax.spines.values(): s_.set_visible(False)
grp_edges = [i for i in range(1, len(HM.index)) if GROUP[HM.index[i]] != GROUP[HM.index[i - 1]]]
for e_ in grp_edges: ax.axhline(e_ - 0.5, color="white", lw=3)
cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.02); cb.set_label("그때까지 백분위(0~100)", color=MUTED, fontsize=8); cb.ax.tick_params(labelsize=7.5, colors=MUTED)
if not BOK_STYLE: fig.suptitle(title1, fontsize=10, color=INK, x=0.01, ha="left")
h_ = foot(fig, f"칸 위 큰 숫자: 그 고점일 값의 백분위 — {HIST0}부터 고점 전 달 말까지의 월말 값에 고점일 값 하나를 더한 기록 안의 순위(배당수익률은 낮을수록 높게). "
              f"굵은 테두리: 경고(백분위 {TH} 이상). 칸 아래 작은 숫자: 고점일 값. 수급·신용 지표 4개는 고점일 시가총액 대비(%), 거래대금·개인 순매수는 고점 전에 끝난 달까지 3개월.\n"
              f"자료: {SRC_KRX}, {SRC_ECOS_IDX}, {SRC_ECOS_M}·거래대금 일평균, 한국은행 ECOS 901Y055 투자자별 순매수(개인), {SRC_GDP}, 금융투자협회 FreeSIS(투자자예탁금·신용거래융자).")
fig.tight_layout(rect=(0, h_, 1, 1 if BOK_STYLE else 0.95)); save(fig, "fig1_heatmap.png", title1.replace("\n", " "))

# %%
# 그림 2 — 배당수익률(주가 수준)·이익/GDP(이익의 높이) 월말 시계열, 경고 달, 고점일 값.
BOTH = [t_ for t_ in PK_T if PKV[t_]["배당수익률_백분위_월말"] >= TH and PKV[t_]["이익/GDP_백분위_월말"] >= TH]
assert BOTH, "함께 경고인 고점이 없다 — 제목 틀이 맞지 않는다"
def which(t_):
    a_, b_ = PKV[t_]["배당수익률_백분위_월말"] >= TH, PKV[t_]["이익/GDP_백분위_월말"] >= TH
    return "둘 다" if a_ and b_ else "배당수익률만" if a_ else "이익/GDP만" if b_ else "둘 다 임계치 아래"
_grp = {}
for t_ in PK_T:
    if t_ not in BOTH: _grp.setdefault(which(t_), []).append(t_)
title2 = (f"5개 고점 중 배당수익률과 GDP 대비 기업이익(이익/GDP)이 함께 경고였던 것은 {'·'.join(BOTH)}년{'뿐이다' if len(BOTH) == 1 else '이다'}\n"
          + ", ".join(f"{'·'.join(v_)}년은 {k_}" for k_, v_ in _grp.items()))
EP0_T = EP0.start_time
fig, axs = plt.subplots(2, 1, figsize=(8.4, 6.0), sharex=True)
for ax, (nm, ser, pser, col, lab) in zip(axs, (("배당수익률", DY, pDY, ORANGE, "배당수익률(%) — 축을 뒤집음: 위로 갈수록 주가가 비싸다(배당수익률이 낮다)"),
                                              ("이익/GDP", EG, pEG, BLUE, "이익/GDP(%) — 거래소 PER에 반영된 이익 ÷ 당시 공표된 4개 분기 명목 GDP"))):
    style(ax)
    t_ = ser.index.to_timestamp(how="end").normalize()
    ax.plot(t_, ser.values, color=col, lw=1.1)
    wm = [p for p in ser.index if p >= EP0 and pser.get(p, 0) >= TH]
    ax.scatter([p.to_timestamp(how="end").normalize() for p in wm], ser[wm].values, s=7, color=RED, zorder=3, label=f"경고 달(그때까지 백분위 {TH} 이상)")
    for pk in PEAKS:
        tg = str(pk.year); v_ = PKV[tg][nm]; pv = PKV[tg][f"{nm}_백분위_월말"]
        ax.axvline(pk, color=GRAY, lw=0.6, ls=":")
        ax.scatter([pk], [v_], s=46, facecolor=RED if pv >= TH else "white", edgecolor=RED, lw=1.3, zorder=4)
        last = pk == PEAKS[-1]
        ax.annotate(f"{tg}\n{v_:.2f}% · {pv:.0f}", (pk, v_), textcoords="offset points", xytext=(-10 if last else 0, -11 if nm == "배당수익률" else 8),
                    ha="right" if last else "center", va="top" if nm == "배당수익률" else "bottom", fontsize=7, color=INK, zorder=6,
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.9))   # 제출 직전 감사 7번: 경고 점·선과 겹치지 않게 흰 바탕
    if nm == "이익/GDP":                                     # 제출 직전 감사 7번: 고점 뒤 마지막 달의 급등은 PER 분모 계단(그림 4) 때문
        lp = ser.dropna().index[-1]
        ax.annotate(f"{lp.month}월 {ser[lp]:.1f}%: 2분기 이익 공시로\nPER 분모가 바뀐 계단(<그림 4>)", (lp.to_timestamp(how="end").normalize(), ser[lp]),
                    textcoords="offset points", xytext=(-8, -2), ha="right", va="center", fontsize=6.6, color=MUTED, zorder=6,
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.9))
    if nm == "배당수익률": ax.invert_yaxis()
    ax.set_ylabel(lab.split(" — ")[0], color=MUTED, fontsize=8.5)
    ax.set_title(lab, fontsize=8.3, color=MUTED, loc="left")
    lo, hi = np.nanmin(ser.values), np.nanmax(ser.values); pad = (hi - lo) * 0.22
    ax.set_ylim((hi + pad, lo - pad) if nm == "배당수익률" else (lo - pad * 0.4, hi + pad))
axs[0].legend(frameon=False, fontsize=7.4, loc="lower left")
axs[1].set_xlabel("월말(고점 표시는 고점일 값)", color=MUTED, fontsize=8.5)
if not BOK_STYLE: fig.suptitle(title2, fontsize=10, color=INK, x=0.01, ha="left")
h_ = foot(fig, f"채운 원: 고점일 값이 경고(백분위 {TH} 이상), 빈 원: 임계치 아래. 숫자: 고점일 값 · 백분위({HIST0}부터 고점 전 달 말까지 월말 값 + 고점일 값). "
              f"경고 달 표시는 기록이 1년 넘게 쌓인 {EP0}부터.\n자료: {SRC_KRX}, {SRC_ECOS_M}, {SRC_GDP}(분기 종료 후 {GDP_LAG}개월째부터 사용).")
fig.tight_layout(rect=(0, h_, 1, 1 if BOK_STYLE else 0.95)); save(fig, "fig2_dy_eg.png", title2.replace("\n", " "))

# %%
# 그림 3 — 거래소 PER 분모 이익(그날 이익)의 계단과 사후 이익(그 날이 든 기간의 이익, 뒤에 공시돼 분모에 들어간 값).
F3_0 = pd.Period(f"{PEAKS[-2].year}-01", "M")                      # 앞 고점(2021년) 해부터 — 두 고점의 분모를 한 그림에
d3 = den.loc[F3_0:].copy()
ed3 = E_d.loc[F3_0.start_time:]
ds = den_step
title3 = (f"거래소 PER의 분모 이익은 공시 후에야 계단처럼 바뀐다 — {pk26.month}월 고점 때 {ds['고점_달_그날_이익_조']:.1f}조 원이던 분모가 "
          f"{int(ds['고점_뒤_첫_계단_달'][5:])}월에 {ds['첫_계단_뒤_이익_조']:.1f}조 원이 되어\n같은 주가로 PER {ds['고점_달_말_PER']:.1f}배가 {ds['같은_주가_고점_달_말_PER']:.1f}배")
fig, ax = plt.subplots(figsize=(8.4, 4.6)); style(ax)
ax.plot(ed3.index, ed3.values, color=INK, lw=1.2, drawstyle="steps-post", label="거래소 PER 분모 이익(그날 시가총액 ÷ 그날 거래소 PER, 일별)")
pt = d3.dropna(subset=["사후_이익_조"])
ax.plot(pt.index.to_timestamp(how="start"), pt.사후_이익_조.values, color=BLUE, lw=1.4, ls="--", drawstyle="steps-post",
        label="사후 이익(해당일이 속한 분기의 최근 4개 분기 이익 — 이후 공시되어 분모에 반영된 값)")
ax.axvline(pk26, color=RED, lw=0.8, ls=":"); ax.text(pk26, ds["고점_달_그날_이익_조"] * 0.45, f"{dot(pk26.date())} 고점 ", color=RED, fontsize=7.4, va="center", ha="right")
P_m = pd.Period(ds["고점_달"], "M"); P_s = pd.Period(ds["고점_뒤_첫_계단_달"], "M")
ax.annotate(f"{dot(ds['고점_달'])} 분모 {ds['고점_달_그날_이익_조']:.1f}조\n(그달 말 PER {ds['고점_달_말_PER']:.2f}배)", (P_m.to_timestamp(how="end"), ds["고점_달_그날_이익_조"]),
            textcoords="offset points", xytext=(-110, 45), ha="right", va="bottom", fontsize=7.2, color=INK, arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.6))
ax.annotate(f"{dot(ds['고점_뒤_첫_날마다_계단'])} 분모 {ds['첫_계단_뒤_이익_조']:.1f}조\n({P_m.month}월 말 주가로 PER {ds['같은_주가_고점_달_말_PER']:.2f}배)",
            (pd.Timestamp(ds["고점_뒤_첫_날마다_계단"]), ds["첫_계단_뒤_이익_조"]), textcoords="offset points", xytext=(-60, 22), ha="right", fontsize=7.2, color=INK,
            arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.6))
ax.set_ylabel("이익(조 원, 최근 4개 분기 합)", color=MUTED, fontsize=8.5); ax.set_xlabel("날짜", color=MUTED, fontsize=8.5)
ax.set_ylim(0, max(d3.그날_이익_조.max(), pt.사후_이익_조.max()) * 1.18)
ax.legend(frameon=False, fontsize=7.2, loc="upper left")
if not BOK_STYLE: ax.set_title(title3, fontsize=9.6, color=INK, loc="left")
h_ = foot(fig, f"그날 시가총액 = 전월 말 시가총액 ÷ 전월 말 종가 × 그날 종가. 사후 이익을 읽는 달: 1분기→6월, 2분기→9월, 3분기→12월, 4분기→이듬해 5월"
              f"(계단이 생기는 달로 자료에서 확인한 매핑). 자료: {SRC_KRX}, {SRC_ECOS_M}.")
fig.tight_layout(rect=(0, h_, 1, 1)); save(fig, "fig3_per_denominator.png", title3.replace("\n", " "))

# %%
# 그림 4 — 두 칸. 왼쪽: 본셈 달의 배당수익률·이익/GDP 산점도(점 색 = 그때까지 중앙값으로 가른 칸), 중앙값 선, 기록 밖 2026년 6월 점.
#          오른쪽: 네 칸의 뒤 24개월 평균 막대(2026년은 찍지 않음 — 뒤 24개월이 아직 없고 기록 밖).
CELL_SHOW = {"둘 다 높음": "배당수익률 낮음·이익/GDP 높음", "주가 수준만 높음": "배당수익률만 낮음", "이익/GDP만 높음": "이익/GDP만 높음",
             "둘 다 낮음": "배당수익률 높음·이익/GDP 낮음"}   # 그림에 보이는 칸 이름(업계 말) — 안쪽 이름·key_numbers 칸은 그대로
CELL_COL = {"둘 다 높음": RED, "주가 수준만 높음": ORANGE, "이익/GDP만 높음": BLUE, "둘 다 낮음": GREEN}
cell_of = lambda p: [nm for nm, a_, b_ in CELLS if (pDY[p] >= SPLIT) == a_ and (pEG[p] >= SPLIT) == b_][0]
WC = pd.DataFrame({"DY": DY.reindex(W), "EG": EG.reindex(W), "칸": [cell_of(p) for p in W]}, index=W)
assert (WC.groupby("칸").size().to_dict() == {c: int(T22m.loc[c, "달수"]) for c in T22m.index})
low = T22m.뒤24개월_평균.idxmin(); assert low == "둘 다 높음", "제목 틀(둘 다 높음이 가장 낮음)이 결과와 맞지 않는다"
assert x26["칸"] == "둘 다 높음" and x26["배당수익률_기록_밖"] and x26["이익GDP_기록_밖"], "제목 틀(2026년 6월이 그 칸의 기록 밖)이 결과와 맞지 않는다"
MED_DY, MED_EG = float(WC.DY.median()), float(WC.EG.median())
title4 = (f"{W0[:4]}~{W1[:4]}년, 배당수익률이 낮고 이익/GDP가 높던 달의 이후 2년 평균은 {pct_s(T22m.loc[low, '뒤24개월_평균'])}%로 네 칸 가운데 가장 낮았다\n"
          f"— {pk26.year}년 {pk26.month}월은 그 칸에 들고, 두 변수 모두 {W0[:4]}~{W1[:4]}년 표본 범위 밖이다")
fig, (axl, axr) = plt.subplots(1, 2, figsize=(9.6, 4.9), gridspec_kw=dict(width_ratios=[1.25, 1.1]))
style(axl, grid_axis="both")
for c in CELL_COL:
    s_ = WC[WC.칸 == c]; axl.scatter(s_.DY, s_.EG, s=14, color=CELL_COL[c], alpha=0.85, label=f"{CELL_SHOW[c]}({len(s_)}개월)", edgecolor="none")
axl.axvline(MED_DY, color=MUTED, lw=0.8, ls="--"); axl.axhline(MED_EG, color=MUTED, lw=0.8, ls="--")
_ml = []                                                         # 중앙값 선 이름은 축 한도를 정한 뒤 단다
axl.add_patch(Rectangle((x26["본셈_배당수익률_범위"][0], x26["본셈_이익GDP_범위"][0]), x26["본셈_배당수익률_범위"][1] - x26["본셈_배당수익률_범위"][0],
                        x26["본셈_이익GDP_범위"][1] - x26["본셈_이익GDP_범위"][0], fill=False, ec=GRAY, lw=0.8, ls=":"))
axl.scatter([x26["배당수익률"]], [x26["이익GDP"]], marker="*", s=170, color=RED, edgecolor=INK, lw=0.6, zorder=5)
axl.annotate(f"{dot(x26['달'])}(이후 2년은 아직 없음)\n배당수익률 {x26['배당수익률']:.2f}% · 이익/GDP {x26['이익GDP']:.2f}%", (x26["배당수익률"], x26["이익GDP"]),
             textcoords="offset points", xytext=(10, -4), ha="left", va="top", fontsize=7, color=RED)
axl.set_xlim(max(WC.DY.max(), x26["배당수익률"]) + 0.15, min(WC.DY.min(), x26["배당수익률"]) - 0.1)   # 뒤집음: 오른쪽이 주가 수준 높음
axl.set_ylim(min(WC.EG.min(), x26["이익GDP"]) - 0.6, max(WC.EG.max(), x26["이익GDP"]) + 0.9)
axl.text(MED_DY, axl.get_ylim()[1], f" 중앙값 {half_up(MED_DY, 2)}%", fontsize=6.6, color=MUTED, va="top", ha="left")
axl.text(axl.get_xlim()[1], MED_EG, f"중앙값 {half_up(MED_EG, 2)}% ", fontsize=6.6, color=MUTED, va="bottom", ha="right")
axl.set_xlabel("배당수익률(%, 월말) — 축을 뒤집음: 오른쪽일수록 주가가 비쌈", color=MUTED, fontsize=8)
axl.set_ylabel("이익/GDP(%, 월말)", color=MUTED, fontsize=8.5)
axl.legend(frameon=False, fontsize=6.8, loc="upper left", title=f"{dot(W0)}~{dot(W1)}({len(W)}개월)", title_fontsize=7)
axl.set_title("왼쪽: 두 변수(점선 상자 = 표본 기간 값의 범위)", fontsize=8.3, color=MUTED, loc="left")
style(axr)
xs_ = np.arange(len(CELLS)); vals = [float(T22m.loc[c, "뒤24개월_평균"]) for c, *_ in CELLS]
axr.bar(xs_, vals, color=[CELL_COL[c] for c, *_ in CELLS], width=0.62)
axr.axhline(0, color=MUTED, lw=0.7)
for x_, (c, *_), v_ in zip(xs_, CELLS, vals):
    axr.text(x_, v_ + (0.6 if v_ >= 0 else -0.6), f"{pct_s(v_)}%\n({int(T22m.loc[c, '달수'])}개월)", ha="center", va="bottom" if v_ >= 0 else "top", fontsize=7.6, color=INK)
axr.set_xticks(xs_); XT_SHOW = {"둘 다 높음": "배당수익률 낮음\n이익/GDP 높음", "주가 수준만 높음": "배당수익률만\n낮음", "이익/GDP만 높음": "이익/GDP만\n높음", "둘 다 낮음": "배당수익률 높음\n이익/GDP 낮음"}
axr.set_xticklabels([XT_SHOW[c] for c, *_ in CELLS], fontsize=6.9)
lo_, hi_ = min(vals + [0]), max(vals + [0]); axr.set_ylim(lo_ - 4, hi_ + 5)
axr.set_ylabel("향후 24개월 지수 수익률 평균(%)", color=MUTED, fontsize=8.5)
axr.set_title(f"오른쪽: 네 칸의 이후 2년({pk26.year}년은 표시하지 않음)", fontsize=8.3, color=MUTED, loc="left")
if not BOK_STYLE: fig.suptitle(title4, fontsize=10, color=INK, x=0.01, ha="left")
h_ = foot(fig, f"점 색(칸)은 그 달까지의 기록({HIST0}~)으로 산정한 백분위가 {SPLIT} 이상인지로 분류(배당수익률은 낮을수록 경고 방향). 점선 중앙값 선은 {W0}~{W1} {len(W)}개월 값의 중앙값(참고) — "
              f"따라서 선과 점 색이 어긋나는 점이 있다. 향후 24개월 = 월말 종가 기준 단순 수익률.\n자료: {SRC_KRX}, {SRC_ECOS_M}, {SRC_GDP}.")
fig.tight_layout(rect=(0, h_, 1, 1 if BOK_STYLE else 0.94)); save(fig, "fig4_lamont.png", title4.replace("\n", " "))

# %%
# key_numbers.json — 이 절의 칸 「figures」(제목·파일 sha, 그림 0의 값, 그림 4 중앙값 선)
kn_update("figures", dict(
    src_sha256=sha("peaks_src.py"), 그림=FIGS, 그림0=FIG0, 그림4_중앙값_선=dict(배당수익률=rd(MED_DY, 3), 이익GDP=rd(MED_EG, 3), 기간=f"{W0}~{W1}"),
    글꼴=str(Path(FONT_USED).relative_to(Path.cwd())) if FONT_USED.startswith(str(Path.cwd())) else FONT_USED, matplotlib=matplotlib.__version__,
    written_utc=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")))
print("저장:", KN_PATH, "칸 「figures」 ·", ", ".join(FIGS))
