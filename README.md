# Books EDA — Exploratory Data Analysis

A beginner-friendly Python script that performs Exploratory Data Analysis on a scraped books dataset.
It uses only the standard `csv` module and `matplotlib` to uncover patterns in price, ratings, and availability — no pandas or numpy required.

---

## Technologies Used

- Python 3
- `csv` — built-in module for loading the dataset
- `matplotlib` — for bar chart visualizations

---

## How to Run

1. **Make sure `books_data.csv` exists** in the same directory.
   *(Generate it first by running `books_scraper.py` from the scraping project.)*

2. **Install matplotlib** (if not already installed):
   ```bash
   pip install matplotlib
   ```

3. **Run the analysis:**
   ```bash
   python eda_analysis.py
   ```

4. **Output:**
   - Summary statistics printed to the terminal
   - Two bar charts displayed and saved as `eda_charts.png`

---

## Insights Provided

| Area | What You Learn |
|---|---|
| **Price** | Average, min, and max book prices |
| **Ratings** | Distribution of 1★–5★ ratings across books |
| **Availability** | How many books are in stock |
| **Price vs Rating** | Whether higher-rated books cost more |
| **Data Issues** | Missing values, small sample size, format inconsistencies |

---

## Project Structure

```
books-eda/
├── eda_analysis.py   # Main EDA script
├── books_data.csv    # Input dataset (from scraper project)
├── eda_charts.png    # Auto-generated charts
└── README.md         # This file
```