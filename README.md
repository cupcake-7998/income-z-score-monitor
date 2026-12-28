# Income Z-Score Monitor

Screen numeric values for unusually large deviations from their mean.

## Live Streamlit app

[Open Income Z-Score Monitor](https://income-z-score-monitor-tpqbcrnhg8ovywk42pgrma.streamlit.app/)

## Overview

A Z-score expresses a value in standard-deviation units. The adjustable threshold supports exploratory screening across numeric columns.

## Features

- Upload a CSV or use the bundled sample.
- Choose a numeric column and adjust the absolute Z-score threshold.
- Review flagged records and their Z-scores.
- Download a report with flags and scores.

## Method

Z-score screening using the sample mean and standard deviation.

## Flow diagram

```mermaid
flowchart TD
  A[Load retail CSV] --> B[Choose numeric column and threshold]
  B --> C[Measure distance from the mean]
  C --> D[Flag values beyond the threshold]
  D --> E[Review or download report]
```

**In simple English:** Follow the arrows from the CSV input through the analysis to the report or visualization.

## Concepts and tools in simple English

- **Mean:** the arithmetic average.
- **Standard deviation:** a measure of how spread out values are.
- **Z-score:** how many standard deviations a value is above or below the mean.

- **Python:** the programming language used for the app and analysis.
- **Streamlit:** turns Python code into an interactive web page.
- **Pandas:** reads CSV files and works with rows and columns.
- **NumPy:** supports numeric calculations.
- **Matplotlib and Seaborn:** create charts where the project needs them.

## Dataset and input requirements

`retail_customer_orders.csv` contains 1,200 **synthetic** retail-order records created for learning; it is not real customer data. The app loads the copy in this project folder when no upload is provided.

Choose a numeric column with non-zero variance.

Sample columns: `CustomerAge`, `AnnualIncome`, `ItemsCount`, `DiscountRate`, `DeliveryDays`, `City`, `OrderChannel`, `ProductCategory`, `Membership`, and `OrderValue`.

## Technology

Python, Streamlit, Pandas, NumPy, Matplotlib, and Seaborn

## Run locally

Python 3.10 or later is recommended.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

On macOS or Linux, activate the environment with `source .venv/bin/activate` instead of the PowerShell activation command. Streamlit prints the local URL when the app starts.

Open `app.ipynb` in VS Code or Jupyter for the project guide, sample data, data preview, and code arranged in setup, input, and analysis cells. Use `app.py` as the runnable Streamlit entry point.

## Repository contents

```text
.
|-- app.py
|-- app.ipynb
|-- retail_customer_orders.csv
|-- requirements.txt
|-- README.md
`-- .gitignore
```

## Interpretation and limitations

Z-scores can be sensitive to skew and extreme values. A threshold is a review rule, not proof that a record is wrong.

This is an educational example. Review data quality and domain context before using results to make decisions.
