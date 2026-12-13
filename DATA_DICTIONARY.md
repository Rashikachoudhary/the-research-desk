# Data Dictionary

## Research Input

| Field | Description |
|---|---|
| Stock Ticker | Identifier of the selected equity |
| Exchange | Stock exchange on which the equity is listed |
| Period | Historical market analysis duration |

## Market Data

| Field | Description |
|---|---|
| Date | Historical trading date |
| Open | Opening stock price |
| High | Highest stock price during the trading session |
| Low | Lowest stock price during the trading session |
| Close | Closing stock price |
| Volume | Number of shares traded |
| Currency | Currency associated with the instrument |
| Latest Close | Most recent available closing price |
| Previous Close | Previous trading session closing price |
| Daily Return | Percentage change between consecutive closing prices |
| Cumulative Return | Percentage change over the selected historical period |

## Technical Indicators

### Simple Moving Average

SMA represents the average closing price over a specified number of trading sessions.

SMA = Sum of closing prices / Number of observations

The application displays 20-day and 50-day moving averages.

### Relative Strength Index

RSI measures price momentum on a scale from 0 to 100.

RSI = 100 - 100 / (1 + RS)

RS represents the ratio of average gains to average losses.

The application displays the 14-period RSI.

### Moving Average Convergence Divergence

MACD measures the relationship between short-term and long-term exponential moving averages.

MACD = EMA(12) - EMA(26)

The signal line is commonly calculated using a 9-period EMA of MACD.

## News Data

| Field | Description |
|---|---|
| Headline | Title of the retrieved news article |
| Source | Publisher or news provider |
| Publication Date | Article publication timestamp |
| URL | Reference to the original article |
| Sentiment | Interpretation of available news evidence |

## Macroeconomic Data

| Indicator | Description |
|---|---|
| GDP Growth | Annual percentage growth of economic output |
| Inflation | Annual change in consumer prices |
| Real Interest Rate | Interest rate adjusted for inflation |
| Unemployment | Percentage of the labor force without employment |
| Observation Year | Year associated with the economic indicator |

## Research Memo

| Section | Description |
|---|---|
| Executive Summary | Combined overview of specialist findings |
| Positive Evidence | Supportive findings from available data |
| Negative Evidence | Unfavorable findings from available data |
| Risks | Relevant financial and analytical risks |
| Limitations | Missing information and research constraints |
| Conclusion | Overall interpretation of the collected evidence |

## Reliability Parameters

| Parameter | Weight | Description |
|---|---:|---|
| Completeness | 30% | Availability of expected data |
| Freshness | 25% | Recency of available observations |
| Source Quality | 25% | Assigned quality of source provenance |
| Agent Execution | 10% | Successful execution of required data agents |
| Consistency | 10% | Validity of available data |

Each parameter is evaluated on a scale from 0 to 100.

The final reliability score is a weighted data-quality assessment, not a probability of successful investment.

## Workflow Status

| Status | Meaning |
|---|---|
| Pending | Agent is waiting for execution |
| Running | Agent execution is in progress |
| Completed | Agent successfully finished |
| Failed | Agent encountered an execution failure |
| Skipped | Agent execution was intentionally omitted |
| Unavailable | Required information could not be obtained |

## Data Modes

Live mode retrieves external financial information.

Demo mode uses synthetic data for demonstration and testing.

The LLM provider configuration is independent of the selected data mode.