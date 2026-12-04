# 일 「결론 셈 먼저 다른 길로」 — 회귀를 탐색 코드(a20_reg.py의 손으로 짠 Newey-West)와 다른 구현(statsmodels HAC)으로.
# 자료는 recheck.py가 거래소 파일·ECOS 원자료에서 새로 만든 reg_panel.csv(뒤 24개월 로그 수익률, 로그 배당수익률, 이익/GDP).
# 고스트덱 「측정·모형」: 100·ln(P_{t+24}/P_t) = a + b·ln(DY_t) + c·(E/GDP)_t + e, t = 2010-01~2022-12, NW 시차 24.
import json, sys, pandas as pd, numpy as np, statsmodels.api as sm
HERE = "/Users/jarvis/py-work/econ-final/scratch/saeteul-recheck"
fn = sys.argv[1] if len(sys.argv) > 1 else "reg_panel.csv"
D = pd.read_csv(f"{HERE}/{fn}", index_col=0).dropna()
print("회귀 자료", fn, "관측", len(D), D.index[0], "~", D.index[-1])
out = {}
for cols in (["logDY"], ["EGDP"], ["logDY", "EGDP"]):
    X = sm.add_constant(D[cols]); r = {}
    for corr in (False, True):
        f = sm.OLS(D.r, X).fit(cov_type="HAC", cov_kwds={"maxlags": 24, "kernel": "bartlett", "use_correction": corr})
        r["보정" if corr else "보정 없음"] = {c: (round(float(f.params[c]), 2), round(float(f.tvalues[c]), 2)) for c in cols}
        r2 = round(float(f.rsquared), 3)
    out[" + ".join(cols)] = r
    print(" + ".join(cols).ljust(14), "| 보정 없음:", r["보정 없음"], "| 소표본 보정:", r["보정"], "| R2", r2)
json.dump(out, open(f"{HERE}/reg_out_{fn.replace('.csv','')}.json", "w"), ensure_ascii=False, indent=1)
