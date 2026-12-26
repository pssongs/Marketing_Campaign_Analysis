[English](README.md) | 한국어

# 마케팅 캠페인 분석

Python, SQL, DuckDB, pandas, Parquet을 사용한 마케팅 캠페인 성과 종단(end-to-end) 분석 프로젝트입니다. 관계형 데이터셋을 프로파일링하고, SQL로 비즈니스 질문에 답하고, 결과를 차트로 보여 주는 연습을 위해 만들었습니다.

프로젝트의 핵심 질문은 다음과 같습니다. **마케팅 예산은 어디에 쓰이고, 무엇을 만들어 내며, 어디에서 더 잘 쓸 수 있을까?**

> 이 데이터셋은 합성(synthetic) 데이터입니다. 따라서 분석 결과는 이 연습용 데이터에 대한 것이며, 실제 마케팅 성과에 대한 주장이 아닙니다.

## 프로젝트 목표

- 분석에 앞서 데이터를 신뢰할 수 있는지 확인한다.
- 11월과 12월에 전환(conversion)이 급증하는 이유는 무엇인가?
- 어떤 오디언스와 채널의 성과가 가장 좋으며, 그 차이는 의미 있는 수준인가?
- 어트리뷰션(attribution) 모델(first-touch vs. last-touch)의 선택이 결과를 바꾸는가?

## 데이터셋

SQLShed의 [Marketing Campaigns Practice Dataset](https://sqlshed.com/practice-datasets/marketing-campaigns/)을 사용했으며, CC0(퍼블릭 도메인) 라이선스입니다. Parquet 테이블 5개, 약 303,600행으로 구성됩니다.

| 테이블 | 행 수 | 기본키(PK) | 외래키(FK) | 설명 |
|---|---:|---|---|---|
| `channels` | 9 | `channel_id` | | 마케팅 채널과 속성 |
| `campaigns` | 600 | `campaign_id` | `channel_id` | 예산, 기간, 목표(objective) |
| `ad_groups` | 3,000 | `ad_group_id` | `campaign_id` | 타깃 오디언스별 광고 그룹 |
| `daily_performance` | 260,000 | `performance_id` | `ad_group_id` | 일별 노출수, 클릭수, 광고비, 전환수, 전환 가치 |
| `conversions` | 40,000 | `conversion_id` | `ad_group_id`, first/last-touch 채널 ID | 개별 전환 이벤트 |

## 저장소 구조

```text
.
├── data/
│   ├── raw/                 # 원본 Parquet 파일 (커밋하지 않음)
│   └── processed/           # 저장된 쿼리 결과(CSV)와 차트 이미지(PNG)
├── notebooks/
│   ├── 01_data_profiling.ipynb
│   ├── 02_analysis.ipynb
│   └── 03_visualization.ipynb
├── src/
│   └── setup.py             # DuckDB 연결 및 테이블 등록
├── requirements.txt
└── README.md
```

## 실행 방법

1. SQLShed에서 Parquet 파일 5개를 내려받아 `data/raw/`에 넣습니다.
2. 프로젝트 루트에서 다음을 실행합니다.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook
```

3. 노트북을 순서대로 실행합니다.
   1. `notebooks/01_data_profiling.ipynb`
   2. `notebooks/02_analysis.ipynb`
   3. `notebooks/03_visualization.ipynb`

노트북은 `src/setup.py`를 통해 Parquet 파일을 불러오며, 이 파일이 5개 테이블에 대한 DuckDB 뷰를 만듭니다. 패키지 버전은 `requirements.txt`에 있습니다 (테스트 환경: Python 3.14.2).

## 데이터 품질 메모

- 모든 기본키와 외래키가 유효하고 중복이 없습니다. NULL은 `campaigns.ended_on`에만 있으며, 진행 중인 캠페인을 뜻합니다.
- `daily_performance`와 `conversions`는 서로 일치하지 않습니다. 전환 수는 34,392건 vs. 40,000건, 전환 가치는 $2.52M vs. $3.28M입니다. 시작일이 8일 차이 나는 것은 이 차이의 일부만 설명합니다. 숫자를 억지로 맞추지 않고 차이를 그대로 문서화했으며, 광고비 기반 KPI는 모두 `daily_performance`를 사용했습니다.
- `touch_count = 1`인 전환의 약 37%는 first-touch 채널과 last-touch 채널이 서로 다릅니다. 터치가 한 번이면 이런 일은 불가능합니다. 그래서 두 채널 필드를 실제 고객 경로가 아니라 데이터셋의 어트리뷰션 산출값으로 해석했습니다.
- 2025년 말은 데이터가 일부만 포함된 구간입니다. 하루에 집계되는 광고 그룹 수가 2025년 10월 약 763개에서 12월 약 212개로 줄었기 때문에, 2025년 11~12월은 2024년과 직접 비교하지 않았습니다.

## 주요 분석 결과

**1. 전환은 두 해 모두 11월과 12월에 정점을 찍으며, 2024년의 급증은 광고 그룹당 광고비 증가에서 비롯되었습니다.**
대부분의 달은 전환이 1,400~1,700건이고, 12월에는 2024년과 2025년 모두 약 2,500건에 이릅니다. 진행 중인 캠페인 수와 배정 예산으로는 이를 설명할 수 없었습니다. 2024년 10월에서 11월 사이 광고비는 59%, 전환은 79% 늘어 전환당 비용이 약 11% 낮아졌습니다. 집계된 광고 그룹 수는 하루 약 300개로 변하지 않았지만, 광고 그룹당 일 광고비는 $13.32에서 $22.27로 올랐습니다. 데이터로는 광고비가 왜 늘었는지 알 수 없고, 전환과 함께 움직였다는 점만 확인할 수 있습니다.

![월별 광고비와 전환](data/processed/02_spend_vs_conversions.png)

**2. 어트리뷰션 모델을 바꿔도 채널별 합계는 거의 달라지지 않습니다.**
개별 전환의 약 36%는 first-touch와 last-touch에서 서로 다른 채널로 인정되지만, 채널별 합계의 변화는 -2.1%~+2.5%에 그칩니다. 대부분의 고객 여정은 여러 번의 터치로 이루어져 있고(중앙값 3회, 4회 이상이 39%), 두 모델이 서로 다른 채널을 자주 가리키는데도 합계는 거의 같게 나옵니다.

![어트리뷰션 비교](data/processed/04_attribution_comparison.png)

**3. 유료 오디언스, 목표, 채널 중 어느 것도 지출한 비용보다 많은 전환 가치를 만들지 못했습니다.**
유료 채널 기준으로 24개 오디언스-목표 조합의 ROAS(광고비 대비 전환 가치)는 0.43~0.61이고, 채널별 ROAS는 0.51~0.56입니다. Display가 가장 많은 광고비(약 29%)를 받고 채널별 총량은 약 4배 차이가 나지만, 효율은 거의 비슷합니다. 순위는 목표에 따라 달라지므로, 항상 가장 좋은 오디언스나 채널은 없습니다. Email, Organic Search, Direct는 광고비가 없지만 전환 가치의 약 31%를 차지하며, 이 채널들은 ROAS로 평가할 수 없습니다.

![오디언스·목표별 유료 ROAS](data/processed/05_audience_objective_roas.png)

[분석 결과](findings.ko.md)