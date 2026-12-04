# 최저시급 한 시간의 외식 구매력

최저임금과 밥값이 함께 오른 뒤에도 한 시간치 임금으로 예전만큼 먹을 수 있을까? 전국의 장기 변화와 16개 지역의 네 메뉴를 비교했다.

2020년과 2026년의 1~9월을 비교하면 전국 외식 구매력은 6.08% 줄었다. 16개 지역과 4개 메뉴를 짝지어도 64쌍 모두 구매량이 줄었다. 감소율이 가장 큰 대전(31.15%)과 가장 작은 광주(3.68%)의 메뉴가 모두 김치찌개백반이었다. 16개 지역 중 14곳에서 감소 폭이 가장 큰 메뉴는 김밥이었다.

지역·메뉴별 금액은 공표 평균가격으로 계산했다. 최저임금 인상분이 음식값에 전가된 정도를 추정하려면 식당별 급여와 음식 가격, 다른 비용의 변화까지 알아야 한다. [전병힐·송헌재·신우리(2021)](https://kci.go.kr/kciportal/landing/article.kci?arti_id=ART002705209)

## 본문 그림과 숫자 찾기

본문의 표제와 자료 출처는 그림 바깥에 붙였다. 아래 번호는 보고서 순서다. 셀 이름은 노트북의 셀 ID다. [통합 숫자 대조표](data/processed/number_check.csv)에는 반올림 전 값, 단위, 셀 ID와 원자료 파일명이 있다.

| 그림 및 결과 | 계산 셀 / 그림 셀 | 원자료와 비교 단위 |
|---|---|---|
| [1. 전국 구매력](figures/figure1_national.png) 322.35 → 302.74 | national / figure1 | 01 + 02, 2000년 1월 기준 각 해 1~9월 평균 |
| [2. 연간 상승률과 시도 수](figures/figure5_annual_trend.png) 2022년 전국 −2.16%, 2026년 상승 12곳 | annual-trend / fig-annual-trend | 01 + 02, 전년 동기 |
| [3. 메뉴별 변화율](figures/menu_heatmap.png) 백반 −31.15%와 −3.68%, 김밥 14곳 | all_menu_years, all_menu_changes, menus_numbers / menu_heatmap | 01 + 05, 각 해 1~9월 가격으로 2020·2026년 비교 |
| [4. 한 그릇 값과 시급](figures/figure_hour.png) 대전 백반 21개월, 제주 칼국수 39개월 | hour / fig-hour | 01 + 05, 2020년 1월~2026년 9월 81개월 모두 사용 |
| [5. 수도권 생활임금 비교](figures/menu_time_ranks.png) 백반 경기 41.99분, 인천 42.23분 | menu_ranks / menu_rank_figure | 01 + 03 + 05, 2026년 1~9월 |
| 서울 33.79%, 제주 47.80% | all_wages | 01 + 04, 2025년 4월, 지역별 환산시급 대비 최저시급 |

참가격 보관본의 월별 가격은 81개월 × 16개 지역 × 4개 메뉴 = 5,184건이다. 1~9월만 모으면 7개 연도에 4,032건이다. 김밥 한 줄과 다른 메뉴 한 인분의 구입량을 합산하지 않았다. 지역별 증감률의 중앙값에는 인구·소비 비중을 가중하지 않았다. 광주와 전남은 참가격의 별도 공표지역을 줄여 썼다. 메뉴 조합별 추이는 [연도별 구매량](data/processed/menu_jan_sep.csv)과 [월별 노동시간](data/processed/monthly_minutes.csv)에 있다.

## 실행

1. [Colab에서 analysis.ipynb 열기](https://colab.research.google.com/github/g1230-web/minimum-wage-dining-power/blob/main/analysis.ipynb)를 선택한다.
2. 런타임 메뉴에서 **세션 다시 시작 및 모두 실행**을 선택한다. Python, pandas, Matplotlib을 사용하며 파일 업로드, Google Drive 연결, API 키 없이 실행할 수 있다. Colab 런타임 할당에는 Google 계정 로그인이 필요할 수 있다.
3. 표와 그림은 셀 출력에서 확인한다. 실행한 세션의 파일 창에서 결과 CSV와 PNG도 받을 수 있다.

로컬 실행 시 저장소 전체를 내려받아 루트에서 [analysis.ipynb](analysis.ipynb)를 실행한다. 노트북은 저장소의 원자료를 우선 사용한다. 노트북만 열면 첫 셀에서 공개 저장소의 CSV 5개를 pandas로 직접 읽고, 첫 그림을 그리기 전에 한글 글꼴을 내려받는다. 이때는 인터넷 연결이 필요하다. 저장소 전체나 재현 자료 폴더가 있으면 인터넷 없이 실행할 수 있다. 공개 기관 자료는 수정될 수 있어 분석은 보관본을 기준으로 한다.

## 자료와 다시 받는 방법

| 파일 | 기관과 통계표 | 기간·대상·단위 | 조회 및 수집 기록 |
| --- | --- | --- | --- |
| [01_minimum_raw.csv](data/raw/01_minimum_raw.csv) | 최저임금위원회 「연도별 최저임금 결정현황」 | 적용기간별 전국 법정 최저임금, 원/시간. 사용 기간 2000.01~2026.09 | 「최저임금 현황」에서 적용기간과 시간급 조회. 2020~2026년 조회 기록 2026.11.04. 2000.01·2020·2026 적용액은 2026.12.03 공식 표와 대조. [결정현황](https://www.minimumwage.go.kr/minWage/policy/decisionMain.do) |
| [02_cpi_raw.csv](data/raw/02_cpi_raw.csv) | 국가데이터처 KOSIS 「품목성질별 소비자물가지수(2020=100)」 DT_1J22002 | 2000.01~2026.10 원자료, 월별 외식 지수. 사용 기간 2026.09까지 | 통계표에서 서비스 → 개인서비스 → 외식, 전국·시도, 월, 소비자물가지수 선택 후 CSV 다운로드. 보관본의 최초 조회일은 미기록. 전국 2026.09 지수 128.59는 2026.12.03에 공식 발표와 대조. [KOSIS 통계표](https://kosis.kr/statHtml/statHtml.do?orgId=101&tblId=DT_1J22002) · [국가데이터처 2026년 9월 보도자료](https://mods.go.kr/boardDownload.es?bid=213&list_no=447322&seq=2) |
| [03_living_raw.csv](data/raw/03_living_raw.csv) | 서울특별시·경기도·인천광역시 생활임금 고시 및 연혁 | 2015~2026년 공표 시급 34행. 2020~2026년 추이를 비교하고, 2026년 고시를 네 메뉴에 적용. 원/시간 | 연도별 출처는 CSV의 `source_url`에 있다. 2026년 값은 2026.12.03 지자체 공식 자료와 대조. 보관본의 최초 조회일은 미기록. [서울](https://www.seoul.go.kr/news/news_notice.do?nttNo=448360) · [경기](https://www.gg.go.kr/bbs/boardView.do?bIdx=191448228&bcIdx=601&bsIdx=469&menuId=1547&page=2) · [인천](https://www.incheon.go.kr/eco/ECO080108) |
| [04_regional_wage_raw.csv](data/raw/04_regional_wage_raw.csv) | 고용노동부 「사업체노동력조사」 행정구역·산업·규모별 임금 및 근로시간 | 2023~2025년 매년 4월. 상용 5인 이상 사업체 상용근로자, 전국 및 17개 시도·전체 산업 사용. 원/월, 시간/월 | KOSIS 국내통계 → 노동 → 사업체노동력조사 → 근로실태부문 → 행정구역(시도)/산업/규모별 임금 및 근로시간(상용근로자, 상용근로자 5인 이상 사업체). 보관본의 최초 조회일은 미기록. [KOSIS 통계표 경로 안내](https://kosis.kr/civilComplaint/qnaDetail.do?boardIdx=21317) |
| [05_food_raw.csv](data/raw/05_food_raw.csv) | 한국소비자원 참가격 「지역별 외식비」, 국가데이터처 조사·행정안전부 자료 제공 | 2020.01~2026.09 가격, 김밥 원/줄, 김치찌개백반·자장면·칼국수 원/인분. 16개 지역 전체, 생활임금 비교는 서울·경기·인천 | 2026.11.04 조회. 서비스가격정보 → 외식비 → 연·월 및 지역 선택 후 월별 가격표에서 네 품목을 받음. [참가격 외식비](https://www.price.go.kr/tprice/portal/servicepriceinfo/dineoutprice/dineOutPriceList.do) |

`data/raw/`에는 최종 분석에 입력한 기존 수집 CSV 다섯 개를 그대로 보관했다. 출처별 웹 표와 고시까지 확인하려면 위 메뉴나 원문 링크를 이용한다. 그림용 글꼴의 라이선스는 [OFL](assets/OFL-chart-font.txt)에 있다.

## 계산 및 처리 기준

- 전국 지수는 적용기간으로 시급을 월별 전개하고 같은 월의 외식 물가지수에 연결한다. 월별 지수는 `(해당 월 최저시급 ÷ 2000.01 최저시급) ÷ (해당 월 외식 CPI ÷ 2000.01 외식 CPI) × 100`이다. 각 연도의 1~9월 월별 지수를 산술평균하고, 2020년과 2026년 변화율을 `(2026년 값 ÷ 2020년 값 − 1) × 100`으로 계산한다.
- 결측 없이 이어지는 321개월의 전국·16개 지역만 비교한다. 세종과 전남광주통합특별시는 동일 기간의 연속 계열이 없어 제외한다. 지역 지수는 각 지역의 2000년 1월을 100으로 두므로 지역별 장기 변화에 사용한다. 지역별 한 끼의 가격 차이는 참가격 공표 가격으로 비교한다.
- 메뉴별 노동시간은 `월별 공표 가격 ÷ 해당 시급 × 60`이다. 같은 월과 품목으로 묶어 평균한다. 생활임금은 지자체와 산하기관 및 일부 위탁기관 등 고시에서 정한 대상에게 적용한다. 참가격의 조사 표본과 품질은 지역별로 다를 수 있다.
- 백반 구매력(인분/시간)은 각 연도의 시간당 임금을 1~9월 지역별 김치찌개백반 공표가격 9개의 산술평균으로 나눈 값이다. 2020년과 2026년의 9개월에는 각 시급이 일정했다. 변화율은 연도별 값을 반올림하기 전에 계산했다. 금액을 인분으로 환산한 연속값이므로 실제로 구입한 수량과는 다를 수 있다.
- 지역 환산시급은 4월의 `(월급여액 + 특별급여) ÷ 총근로시간`이다. 상용 5인 이상 사업체 상용근로자 집계로, 개인별 시급의 분포와는 범위가 다르다.

## 보고서 숫자 대조표

노트북의 코드 셀 ID와 결과 파일을 함께 적었다. 원자료 열 이름은 각 CSV 첫 행에서 확인할 수 있다.

| 보고서 수치 | 노트북 코드 셀 ID와 결과 | 원자료와 필요한 행 |
| --- | --- | --- |
| 2020년 322.35, 2026년 302.74, 6.08% 하락 | `national` · [1~9월 구매력 지수](data/processed/purchasing_jan_sep.csv) | `01_minimum_raw.csv` 2000.01·2020·2026 적용기간과 시간급, `02_cpi_raw.csv` 전국 외식 2000.01 및 2020·2026의 1~9월 |
| 2020→2026 명목 최저시급 +20.14%, 외식 CPI 1~9월 평균 +27.93% | `national` · [월별 구매력](data/processed/purchasing_monthly.csv) | `01_minimum_raw.csv` 2020·2026 고시 시간급, `02_cpi_raw.csv` 전국 외식 2020·2026의 1~9월 |
| 2025→2026 전국 구매력 +0.18%, 2026년에 2020년 구매력을 내려면 시간당 10,989원 | `national` · [전체 숫자 대조표](data/processed/number_check.csv) | 앞의 두 파일에서 2020·2025·2026년의 전국 월별 관측값 |
| 2026년 충북 284.54, 전남 311.15 | `regions` · [1~9월 구매력 지수](data/processed/purchasing_jan_sep.csv) | `01_minimum_raw.csv` 2000.01·2026 시간급, `02_cpi_raw.csv` 충북·전남 기준월과 2026.01~09 |
| 2026년 김밥 노동시간 최저시급 서울 22.32·경기 21.51·인천 20.92분 / 생활임금 서울 19.00·경기 17.68·인천 17.98분 | `menus` · [2026년 메뉴 비교](data/processed/menu_summary_2026.csv) | `05_food_raw.csv` 2026.01~09 서울·경기·인천 김밥, `01_minimum_raw.csv` 2026 시간급, `03_living_raw.csv` 2026 생활임금 세 행 |
| 2026년 김치찌개백반의 경기−서울 격차는 가격 +97.22원, 최저시급 +0.57분, 생활임금 −1.01분 | `menus` · [2026년 메뉴 비교](data/processed/menu_summary_2026.csv) | `05_food_raw.csv` 2026.01~09 서울·경기 김치찌개백반, `01_minimum_raw.csv` 2026 시간급, `03_living_raw.csv` 두 지역 생활임금 |
| 백반 구매력 변화율(2020~2026년 최저시급, 1~9월): 서울 -9.35%, 경기 -12.54%, 인천 -6.84% | `stew` · [백반 구매력 비교](data/processed/stew_purchasing_power.csv) | `05_food_raw.csv`의 두 연도×9개월×3개 지역 백반 가격 54개, `01_minimum_raw.csv` 두 연도 시급 |
| 2026년 백반 구매력(서울·경기·인천 순) 최저 1.19·1.17·1.22인분, 생활 1.40·1.43·1.42인분 | `stew` · [백반 구매력 비교](data/processed/stew_purchasing_power.csv) | `05_food_raw.csv`의 2026년 27개 백반 가격, `01_minimum_raw.csv` 2026년 시급, `03_living_raw.csv` 2026년 지역 시급 |
| 2025년 4월 지역 환산시급 서울 29,685원·경기 26,025원·인천 24,055원 | `wages` · [지역 임금 비교](data/processed/regional_wage_comparison.csv) | `04_regional_wage_raw.csv` 서울·경기·인천 2025년 4월의 월급여액·특별급여·총근로시간. 정책임금 비율의 분자는 `01_minimum_raw.csv`·`03_living_raw.csv`의 같은 연도 고시 시급 |
| 하락은 전국 2019→2026 비교(−4.05%)와 서울(−6.09%)·경기(−6.53%)의 2020→2026 비교에서도 유지 | `sensitivity`, `regions` · [보완 점검](data/processed/sensitivity.csv) · [지역별 변화](data/processed/regions_2020_2026.csv) | `01_minimum_raw.csv` 시간급, `02_cpi_raw.csv` 전국 및 지역별 1~9월 외식 지수 |

[전체 숫자 대조표 CSV](data/processed/number_check.csv) · [전국 외식 구매력 추이](figures/figure1_national.png) · [지역별 외식 구매력 변화](figures/figure3_regions.png) · [수도권 메뉴별 필요 노동시간](figures/figure2_menu_minutes.png) · [최저임금 한 시간의 백반 구매력](figures/figure4_meal_servings.png)
