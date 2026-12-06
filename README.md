# Data Profiler — <your team name>

A notebook that profiles any CSV file using only pandas, numpy and matplotlib.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
jupyter notebook profiler.ipynb
```

Then use **Kernel → Restart & Run All**. To profile another file, change `CSV_PATH` in the first code cell.

## Features

- [ ] F1 Overview
- [ ] F2 Missing values
- [ ] F3 Numeric statistics
- [ ] F4 Histograms
- [ ] F5 Categorical summary
- [ ] F6 Alerts
- [ ] F7 Key findings
