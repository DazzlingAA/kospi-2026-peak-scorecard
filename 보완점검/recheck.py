# 일 「결론 셈 먼저 다른 길로」(고스트덱 2판, 2026-12-02) — 탐색 코드(saeteul-explore-3·4)를 부르지 않고 원자료에서 새로 셈.
# 탐색과 다른 길:
#   - PER·PBR·배당수익률·종가: 거래소 일별 파일(krx_kospi_per_pbr_dy_daily.csv)의 실제 그날 값(탐색은 ECOS 월말 값 × 고점일/월말 지수 비율)
#   - 고점일 시가총액: 고점 전 달 말 ECOS 시가총액 × 고점일 종가 ÷ 전 달 말 종가(그날 보이던 나눗수. 탐색은 고점 달 말 시가총액으로 환산)
#   - 이익 = 그날 시가총액 ÷ 그날 거래소 PER (탐색은 고점 달 말 값끼리)
#   - 24개월 수익률: 달력 24개월(탐색은 504영업일)
#   - 백분위: 월말 기준은 「고점 전 달 말까지 월말 값 + 고점일 값」(탐색은 고점 달 말 값까지 넣음), 일별 기준은 2005-01-03~고점일 일별 값
#   - 흐름 지표(개인 순매수·거래대금): 고점 전에 끝난 달까지 석 달, 분모는 고점일 시가총액
#   - 2×2: 그때까지 중앙값(본셈) + 고정 중앙값(2010~2022 전체) + 삼분위(고정·그때까지), 뒤 24개월 수익률은 거래소 파일 종가로
# 정한 값(문턱·가름·본셈 기간·창)은 고스트덱 「측정·모형」의 「정한 값」 줄에서, 고점 날짜는 a21_pbr.py의 PK에서 글자로 읽는다
# (정한것.md 「같이 쓰는 계산」은 아직 비어 있다 — 「원자료 고정」 일에서 적는다).
import re, ast, json, sys, numpy as np, pandas as pd, warnings
warnings.filterwarnings("ignore")
HERE = "/Users/jarvis/py-work/econ-final/scratch/saeteul-recheck"
EX4 = "/Users/jarvis/py-work/econ-final/scratch/saeteul-explore-4"
RAW = "/Users/jarvis/py-work/econ-final/kospi_nb/data/raw"
PRJ = "/Users/jarvis/Library/Mobile Documents/com~apple~CloudDocs/Jarvis/Projects/econ-data-final-report"
GD = f"{PRJ}/새틀-2026-11-28/고스트덱.md"
GDP_F = f"{PRJ}/Inputs/참고/새틀-찾기-2차/d2-ecos-200Y109-10601-nominal-gdp-nsa-quarterly.csv"
OUT = {}

# ---------- 정한 값 읽기 ----------
line = [l for l in open(GD, encoding="utf-8").read().splitlines() if l.startswith("- 정한 값")][0]
TH = int(re.search(r"문턱 (\d+)", line).group(1))
SPLIT = int(re.search(r"가름 (\d+)", line).group(1))
W0, W1 = re.search(r"본셈 (\d{4}-\d{2})~(\d{4}-\d{2})", line).groups()
H = int(re.search(r"창 (\d+)개월", line).group(1))
PK = ast.literal_eval(re.search(r"PK=(\{[^}]*\})", open(f"{EX4}/a21_pbr.py", encoding="utf-8").read()).group(1))
PK = {k: pd.Timestamp(v) for k, v in PK.items()}
print("정한 값: 문턱", TH, "가름", SPLIT, "본셈", W0, "~", W1, "창", H, "| 고점", {k: str(v.date()) for k, v in PK.items()})
OUT["params"] = dict(TH=TH, SPLIT=SPLIT, W0=W0, W1=W1, H=H, PK={k: str(v.date()) for k, v in PK.items()})

# ---------- 원자료 ----------
k = pd.read_csv(f"{EX4}/krx_kospi_per_pbr_dy_daily.csv", parse_dates=["일자"]).set_index("일자").sort_index()
k = k.rename(columns={"종가": "close", "배당수익률": "DY"})[["close", "PER", "PBR", "DY"]].astype(float)
def ecos_m(n):
    s = pd.read_csv(f"{RAW}/ecos/{n}.csv", dtype={"TIME": str}); return pd.Series(s.VALUE.astype(float).values, index=pd.PeriodIndex(s.TIME, freq="M"))
mc_m = ecos_m("kospi_mcap") / 1e9          # 천원 → 조 원
tv_m = ecos_m("kospi_tv_daily") / 1e9      # 일평균 거래대금, 천원 → 조 원
ni_m = ecos_m("net_indiv") / 1e6           # 백만원 → 조 원
per_ecos = ecos_m("kospi_per"); dy_ecos = ecos_m("kospi_divy")
e = pd.read_csv(f"{RAW}/ecos/kospi_daily.csv", dtype={"TIME": str}); px_e = pd.Series(e.VALUE.astype(float).values, index=pd.to_datetime(e.TIME))
def freesis(fn, col_idx, skip):
    x = pd.read_excel(f"{RAW}/freesis/{fn}", header=None)
    x = x[x[0].astype(str).str.match(r"^\d{4}/\d{2}/\d{2}$")]
    s = pd.to_numeric(x[col_idx].astype(str).str.replace(",", ""), errors="coerce")
    return pd.Series(s.values / 1e6, index=pd.to_datetime(x[0], format="%Y/%m/%d")).sort_index().dropna()   # 백만원 → 조 원
dep = freesis("증시자금추이.xlsx", 1, 3)       # 투자자예탁금
mar = freesis("신용공여잔고추이.xlsx", 2, 4)    # 신용거래융자 유가증권
q = pd.read_csv(GDP_F); q = q[q.TIME.str.contains("Q")]
gq = pd.Series(q.DATA_VALUE.astype(float).values / 1e3, index=pd.PeriodIndex(q.TIME, freq="Q"))  # 십억원 → 조 원
g4 = gq.rolling(4).sum()
def gdp_vis(t):   # 그날(그 달) 나와 있던 직전 분기까지 네 분기 — 고스트덱 「측정·모형」(2)
    p = (t.to_period("Q") if isinstance(t, pd.Timestamp) else t.asfreq("Q")) - 1
    return g4.get(p, np.nan)

# ---------- 길끼리 맞춰 보기(원자료 대조) ----------
ov = k.close.index.intersection(px_e.index)
print("대조: 거래소 종가 vs ECOS 일별 종가, 겹친 날", len(ov), "최대 차이", round(float((k.close[ov] - px_e[ov]).abs().max()), 4))
km = k.groupby(k.index.to_period("M")).last(); km_day = k.index.to_series().groupby(k.index.to_period("M")).last()
cm = km.index.intersection(per_ecos.index)
dper = (km.PER[cm] - per_ecos[cm]).abs(); ddy = (km.DY[cm] - dy_ecos[cm]).abs()
print("대조: 거래소 월말 PER vs ECOS 월 PER, 달", len(cm), "다른 달", int((dper > 0.005).sum()), "최대", round(float(dper.max()), 3), dper[dper > 0.005].index.astype(str).tolist()[:10])
print("대조: 거래소 월말 배당수익률 vs ECOS, 다른 달", int((ddy > 0.005).sum()), "최대", round(float(ddy.max()), 3), ddy[ddy > 0.005].index.astype(str).tolist()[:10])
print("대조: 거래소 월말 PER 2026-05·06·07:", [km.PER.get(pd.Period(m, "M")) for m in ("2026-05", "2026-06", "2026-07")])

# ---------- 날마다 시가총액(그날 보이던 나눗수 = 전 달 말 시가총액 ÷ 전 달 말 종가) ----------
pm_close = km.close
div_prev = (mc_m / pm_close).shift(1)       # 달 m에 쓰는 나눗수 = m-1 달 말 값
mc_d = k.close * k.index.to_period("M").map(lambda p: div_prev.get(p, np.nan)).values
mc_d = mc_d.dropna()
# FSC 일별 시가총액(2020~)과 견줌 — 이 길의 오차
f = pd.read_csv(f"{RAW}/fsc/idx_kospi.csv", dtype=str); f = f[f.idxNm == "코스피"].drop_duplicates("basDt")
fsc_mc = pd.Series(f.lstgMrktTotAmt.astype(float).values / 1e12, index=pd.to_datetime(f.basDt)).sort_index()
cc = fsc_mc.index.intersection(mc_d.index); err = 100 * (mc_d[cc] / fsc_mc[cc] - 1)
print("대조: 날마다 시가총액(전 달 나눗수) vs 금융위 일별 시가총액, 겹친 날", len(cc), "오차 % 중앙값", round(float(err.median()), 3), "최대 |오차|", round(float(err.abs().max()), 2))
mc_pk = {kk: float(mc_d[d]) for kk, d in PK.items()}
print("고점일 시가총액(조 원): 이 길", {kk: round(v, 1) for kk, v in mc_pk.items()}, "| 금융위", {kk: round(float(fsc_mc[d]), 1) for kk, d in PK.items() if d in fsc_mc.index})
OUT["mc_pk"] = mc_pk

# ---------- 지표 계열 ----------
gdp_d = pd.Series([gdp_vis(t) for t in k.index], index=k.index)
gdp_mm = pd.Series({p: gdp_vis(p) for p in mc_m.index})
lp = np.log(px_e)
def ret_cal24(s):   # 달력 24개월: 그날 ÷ (그날 − 24개월) 이전 마지막 거래일 종가
    base = s.reindex(s.index - pd.DateOffset(months=H), method="ffill").values
    return pd.Series(100 * (s.values / base - 1), index=s.index)
r24_d = ret_cal24(px_e).loc["2005-01-03":]
vol_d = (100 * lp.diff().rolling(60).std(ddof=1) * np.sqrt(252)).loc["2005-01-03":]
mcg_d = 100 * mc_d / gdp_d.reindex(mc_d.index)
eg_d = 100 * (mc_d / k.PER.reindex(mc_d.index)) / gdp_d.reindex(mc_d.index)
dep_d = 100 * dep.reindex(mc_d.index, method="ffill") / mc_d
mar_d = 100 * mar.reindex(mc_d.index, method="ffill") / mc_d
# 월말 계열(월말 날 값)
M = lambda s: s.groupby(s.index.to_period("M")).last()
E_m = mc_m / km.PER.reindex(mc_m.index)
eg_m = 100 * E_m / gdp_mm
mcg_m = 100 * mc_m / gdp_mm
depm = 100 * M(dep).reindex(mc_m.index) / mc_m
marm = 100 * M(mar).reindex(mc_m.index) / mc_m
ni3 = ni_m.rolling(3).sum(); tv3 = tv_m.rolling(3).mean()
ni3_m = 100 * ni3 / mc_m; tv3_m = 100 * tv3 / mc_m

def last_full_month(d):   # 고점일까지 다 끝난 마지막 달(고점일이 그 달 마지막 거래일이면 그 달)
    p = d.to_period("M"); return p if km_day.get(p) == d else p - 1

# ---------- 백분위 ----------
def pct(hist, v, low=False):
    hist = np.asarray(pd.Series(hist).dropna(), float)
    return 100 * (np.mean(hist >= v) if low else np.mean(hist <= v))
def pct_month(series_m, v, d, low=False):     # 2005-01 ~ 고점 전 달 말 월말 값 + 고점일 값
    h = series_m.loc[pd.Period("2005-01", "M"): d.to_period("M") - 1].dropna()
    return pct(np.append(h.values, v), v, low)
def pct_daily(series_d, d, low=False):        # 2005-01-03 ~ 고점일 일별 값
    h = series_d.loc[:d].dropna(); return pct(h.values, h.iloc[-1], low)

# ---------- ② 세 값 + PBR, 고점 다섯, 두 기준 ----------
rows = []
for kk, d in PK.items():
    v = dict(DY=k.DY[d], PER=k.PER[d], PBR=k.PBR[d], EG=float(eg_d[d]))
    rows.append(dict(고점=kk, 날=str(d.date()),
        DY=v["DY"], DY_일별=pct_daily(k.DY, d, True), DY_월말=pct_month(km.DY, v["DY"], d, True),
        EG=round(v["EG"], 2), EG_일별=pct_daily(eg_d, d), EG_월말=pct_month(eg_m, v["EG"], d),
        PER=v["PER"], PER_일별=pct_daily(k.PER, d), PER_월말=pct_month(km.PER, v["PER"], d),
        PBR=v["PBR"], PBR_일별=pct_daily(k.PBR, d), PBR_월말=pct_month(km.PBR, v["PBR"], d)))
T2 = pd.DataFrame(rows).set_index("고점").round(1); T2["EG"] = [r["EG"] for r in rows]
print("\n② 고점 다섯의 배당수익률(낮을수록 경고)·이익/GDP·거래소 PER·PBR — 값과 백분위(일별 기준 / 월말 기준)"); print(T2.to_string())
T2.to_csv(f"{HERE}/t_three_values.csv")

# ---------- ③ 성적표 열, 두 기준 ----------
IND = ["24개월 수익률", "60일 변동성", "시총/GDP", "배당수익률", "거래소 PER", "PBR", "거래대금/시총(석 달)", "개인 순매수/시총(석 달)", "예탁금/시총", "신용융자/시총"]
sc = {}; vals = {}
for kk, d in PK.items():
    lf = last_full_month(d); m = mc_pk[kk]
    flow_ni = 100 * ni3[lf] / m; flow_tv = 100 * tv3[lf] / m
    v = {"24개월 수익률": r24_d[d], "60일 변동성": vol_d[d], "시총/GDP": mcg_d[d], "배당수익률": k.DY[d], "거래소 PER": k.PER[d], "PBR": k.PBR[d],
         "거래대금/시총(석 달)": flow_tv, "개인 순매수/시총(석 달)": flow_ni, "예탁금/시총": dep_d[d], "신용융자/시총": mar_d[d]}
    vals[kk] = v
    mon = {"24개월 수익률": M(r24_d), "60일 변동성": M(vol_d), "시총/GDP": mcg_m, "배당수익률": km.DY, "거래소 PER": km.PER, "PBR": km.PBR,
           "거래대금/시총(석 달)": tv3_m, "개인 순매수/시총(석 달)": ni3_m, "예탁금/시총": depm, "신용융자/시총": marm}
    day = {"24개월 수익률": r24_d, "60일 변동성": vol_d, "시총/GDP": mcg_d, "배당수익률": k.DY, "거래소 PER": k.PER, "PBR": k.PBR,
           "예탁금/시총": dep_d, "신용융자/시총": mar_d}
    for nm in IND:
        low = nm == "배당수익률"
        pm_ = pct_month(mon[nm], v[nm], d, low)
        if nm in day:
            pd_ = pct_daily(day[nm], d, low)
        else:   # 월 자료만 있는 흐름 지표 — 일별 기준에서도 월말 기준 값을 씀
            # (흐름 값의 창이 고점 전에 끝난 달까지라, 그 달 말까지의 월말 기록 + 고점일 값)
            h = mon[nm].loc[pd.Period("2005-01", "M"): lf].dropna(); pd_ = pct(np.append(h.values, v[nm]), v[nm])
        sc[(kk, nm)] = (round(float(v[nm]), 3), round(pd_, 1), round(pm_, 1))
print("\n③ 성적표 열 지표 × 고점 다섯: 값 | 백분위(일별 기준) | 백분위(월말 기준)")
T1 = pd.DataFrame({kk: {nm: f"{sc[(kk, nm)][0]} | {sc[(kk, nm)][1]} | {sc[(kk, nm)][2]}" for nm in IND} for kk in PK}); print(T1.to_string())
cnt = {kk: {"일별": int(sum(sc[(kk, nm)][1] >= TH for nm in IND)), "월말": int(sum(sc[(kk, nm)][2] >= TH for nm in IND))} for kk in PK}
print("경고 개수(문턱", TH, "):", cnt)
warn_list = {kk: {b: [nm for nm in IND if sc[(kk, nm)][i] >= TH] for i, b in ((1, "일별"), (2, "월말"))} for kk in PK}
print("2026 경고 지표:", warn_list["2026"])
pd.DataFrame([{"고점": kk, "지표": nm, "값": sc[(kk, nm)][0], "백분위_일별": sc[(kk, nm)][1], "백분위_월말": sc[(kk, nm)][2]} for kk in PK for nm in IND]).to_csv(f"{HERE}/t_score.csv", index=False)
OUT["count"] = cnt; OUT["warn_list"] = warn_list

# ---------- ① 2×2 ----------
km_close = km.close
f24 = 100 * (km_close.shift(-H) / km_close - 1)
W = pd.period_range(W0, W1, freq="M")
DYm = km.DY.loc["2005-01":]; EGm = eg_m.loc["2005-01":].dropna()
def exp_pct(s, low=False):
    return pd.Series({p: pct(s.loc[:p].values, s[p], low) for p in s.index})
pDY = exp_pct(DYm, True); pEG = exp_pct(EGm)
def cells(hiA, loA, hiB, loB, label):
    out = {}
    for a, sa in (("높음", hiA), ("낮음", loA)):
        for b, sb in (("높음", hiB), ("낮음", loB)):
            c = [p for p in W if sa(p) and sb(p)]
            out[f"주가 수준 {a} · 이익/GDP {b}"] = (round(float(f24[c].mean()), 1) if c else np.nan, len(c))
    lowest = min(out, key=lambda x: out[x][0] if out[x][1] else np.inf)
    print(f"  [{label}] " + " | ".join(f"{kk2}: {v[0]}% ({v[1]})" for kk2, v in out.items()) + f"  → 가장 낮은 칸: {lowest}")
    return out, lowest
print(f"\n① 2×2 — 시작 달 {W0}~{W1}, 뒤 {H}개월 지수 수익률 평균(달 수). 거래소 파일 월말 종가·배당수익률, 이익 = ECOS 월말 시총 ÷ 거래소 월말 PER")
res = {}
res["그때까지 중앙값(본셈, 새 코드)"] = cells(lambda p: pDY[p] >= SPLIT, lambda p: pDY[p] < SPLIT, lambda p: pEG[p] >= SPLIT, lambda p: pEG[p] < SPLIT, "그때까지 중앙값(본셈, 새 코드)")
mdy, meg = DYm.loc[W].median(), EGm.loc[W].median()
res["고정 중앙값(2010~2022 전체)"] = cells(lambda p: DYm[p] <= mdy, lambda p: DYm[p] > mdy, lambda p: EGm[p] >= meg, lambda p: EGm[p] < meg, "고정 중앙값(2010~2022 전체)")
dq1, dq2 = DYm.loc[W].quantile([1 / 3, 2 / 3]); eq1, eq2 = EGm.loc[W].quantile([1 / 3, 2 / 3])
res["고정 삼분위(2010~2022 전체, 위·아래 3분의 1)"] = cells(lambda p: DYm[p] <= dq1, lambda p: DYm[p] >= dq2, lambda p: EGm[p] >= eq2, lambda p: EGm[p] <= eq1, "고정 삼분위(2010~2022 전체, 위·아래 3분의 1)")
res["그때까지 삼분위(백분위 66.7 이상·33.3 이하)"] = cells(lambda p: pDY[p] >= 200 / 3, lambda p: pDY[p] <= 100 / 3, lambda p: pEG[p] >= 200 / 3, lambda p: pEG[p] <= 100 / 3, "그때까지 삼분위(백분위 66.7 이상·33.3 이하)")
print("  고정 중앙값: 배당수익률", round(mdy, 3), "이익/GDP", round(meg, 3), "| 고정 삼분위 배당수익률", round(dq1, 3), round(dq2, 3), "이익/GDP", round(eq1, 3), round(eq2, 3))
print("  2026-06 월말: 배당수익률", km.DY[pd.Period("2026-06", "M")], "백분위", round(pDY[pd.Period("2026-06", "M")], 1), "| 이익/GDP", round(EGm[pd.Period("2026-06", "M")], 2), "백분위", round(pEG[pd.Period("2026-06", "M")], 1))
OUT["2x2"] = {kk: {"cells": {c: list(v) for c, v in r[0].items()}, "lowest": r[1]} for kk, r in res.items()}

# 회귀용 자료(statsmodels는 다른 파이썬에 있음 → recheck_reg.py)
reg = pd.DataFrame({"r": 100 * np.log(km_close.shift(-H) / km_close), "logDY": np.log(km.DY), "EGDP": eg_m}).loc[W]
reg.index = reg.index.astype(str); reg.to_csv(f"{HERE}/reg_panel.csv")

# ---------- 곁: 고점 날짜를 규칙(종가 기록 경신 뒤 20% 넘게 내림)으로 다시 고르기 — 판정에는 안 씀 ----------
s = px_e.loc["2005-01-01":]
s = pd.concat([s, k.close[k.index > s.index[-1]]])
peaks = []; run_max = -np.inf; cand = None
for t, v in s.items():
    if v > run_max:
        run_max = v; cand = (t, v)
    elif cand and v <= 0.8 * cand[1] and (not peaks or peaks[-1][0] != cand[0]):
        peaks.append(cand)
print("\n곁: 규칙으로 고른 고점(2005~, 기록 경신 뒤 20% 넘게 내림):", [str(t.date()) for t, _ in peaks])
OUT["rule_peaks"] = [str(t.date()) for t, _ in peaks]
json.dump(OUT, open(f"{HERE}/recheck_out.json", "w"), ensure_ascii=False, indent=1, default=float)

# ---------- 곁 셈(판정 줄 밖) ----------
dd = (k.close[ov] - px_e[ov]).abs(); print("\n곁: 종가 차이 0.01 넘는 날", int((dd > 0.01).sum()), dd[dd > 0.01].round(2).to_dict())
# 거래대금: 고스트덱 규칙(고점일까지 63영업일) — 금융위 일별 거래대금이 있는 2021·2026만 값, 백분위는 월 자료 석 달 기록에 견줌
f_tv = pd.Series(f.trPrc.astype(float).values / 1e12, index=pd.to_datetime(f.basDt)).sort_index()
for kk in ("2021", "2026"):
    d = PK[kk]; v63 = 100 * f_tv.loc[:d].iloc[-63:].mean() / mc_pk[kk]
    h = tv3_m.loc[pd.Period("2005-01", "M"): d.to_period("M") - 1].dropna()
    print(f"곁: 거래대금/시총 {kk} 고점일까지 63영업일 평균 ÷ 고점일 시총 = {v63:.3f}% (월 석 달 기록 + 이 값 백분위 {pct(np.append(h.values, v63), v63):.1f}) | 본 셈(고점 전 끝난 달까지 석 달) {sc[(kk, '거래대금/시총(석 달)')][0]}%")
# GDP 공표 시차를 더 늦춘 정의: 분기 q의 명목 GDP는 분기 끝 달 + 3달째(1분기 → 6월)부터 씀(잠정치가 그 달 초에 나온다고 보고).
def gdp_vis_lag(t):
    p = t.to_period("M") if isinstance(t, pd.Timestamp) else t
    qq = (p - 3).asfreq("Q")            # 석 달 전 달이 든 분기까지
    if (p - 3).month % 3 != 0: qq = qq - 1   # 그 분기가 석 달 전 달에 끝나지 않았으면 한 분기 더 앞
    return g4.get(qq, np.nan)
gdp_m2 = pd.Series({p: gdp_vis_lag(p) for p in mc_m.index}); eg_m2 = (100 * E_m / gdp_m2).loc["2005-01":].dropna()
gdp_d2 = pd.Series([gdp_vis_lag(t) for t in mc_d.index], index=mc_d.index); eg_d2 = 100 * (mc_d / k.PER.reindex(mc_d.index)) / gdp_d2
print("곁: GDP 늦춘 정의 — 고점일에 쓴 분기:", {kk: str(((d.to_period("M") - 3).asfreq("Q") - (0 if (d.to_period("M") - 3).month % 3 == 0 else 1))) for kk, d in PK.items()},
      "| 본 정의:", {kk: str(d.to_period("Q") - 1) for kk, d in PK.items()})
for kk, d in PK.items():
    v = float(eg_d2[d]); print(f"   {kk} 이익/GDP {v:.2f}% 백분위 일별 {pct_daily(eg_d2, d):.1f} · 월말 {pct_month(eg_m2, v, d):.1f} | 배당수익률 백분위 일별 {pct_daily(k.DY, d, True):.1f}")
pEG2 = exp_pct(eg_m2)
cells(lambda p: pDY[p] >= SPLIT, lambda p: pDY[p] < SPLIT, lambda p: pEG2[p] >= SPLIT, lambda p: pEG2[p] < SPLIT, "GDP 늦춘 정의 · 그때까지 중앙값")
me2 = eg_m2.loc[W].median(); cells(lambda p: DYm[p] <= mdy, lambda p: DYm[p] > mdy, lambda p: eg_m2[p] >= me2, lambda p: eg_m2[p] < me2, "GDP 늦춘 정의 · 고정 중앙값")
e1, e2 = eg_m2.loc[W].quantile([1 / 3, 2 / 3]); cells(lambda p: DYm[p] <= dq1, lambda p: DYm[p] >= dq2, lambda p: eg_m2[p] >= e2, lambda p: eg_m2[p] <= e1, "GDP 늦춘 정의 · 고정 삼분위")
cells(lambda p: pDY[p] >= 200 / 3, lambda p: pDY[p] <= 100 / 3, lambda p: pEG2[p] >= 200 / 3, lambda p: pEG2[p] <= 100 / 3, "GDP 늦춘 정의 · 그때까지 삼분위")
reg2 = pd.DataFrame({"r": 100 * np.log(km_close.shift(-H) / km_close), "logDY": np.log(km.DY), "EGDP": eg_m2}).loc[W]; reg2.index = reg2.index.astype(str); reg2.to_csv(f"{HERE}/reg_panel_gdplag.csv")
