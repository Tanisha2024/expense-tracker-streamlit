# 💸 Expense Tracker

A personal finance tracking app built with **Streamlit** and **Jupyter Notebook** to help you monitor, categorize, and visualize your daily expenses.

---


## ✨ Features

- Add, edit, and delete expense entries
- Categorize expenses (Food, Transport, Shopping, Bills, etc.)
- View spending summaries by category and date range
- Interactive charts and visualizations
- Data exploration and analysis via Jupyter Notebook
- Export data to CSV

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python | Core language |
| Streamlit | Web app interface |
| Jupyter Notebook | Data analysis & exploration |
| Pandas | Data manipulation |
| Matplotlib / Plotly | Charts and visualizations |
| CSV / SQLite | Data storage |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/expense-tracker.git
   cd expense-tracker
   ```

2. **Create a virtual environment** *(recommended)*
   ```bash
   python -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Streamlit App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### Running the Jupyter Notebook

```bash
jupyter notebook
```

Open `expense_analysis.ipynb` from the Jupyter dashboard.

---

## 📁 Project Structure

```
expense-tracker/
│
├── app.py                  # Main Streamlit application
├── expense_analysis.ipynb  # Jupyter Notebook for analysis
├── data/
│   └── expenses.csv        # Expense data (auto-created)
├── requirements.txt        # Python dependencies
└── README.md
```

---

## 📦 Requirements

```
streamlit
pandas
matplotlib
plotly
jupyter
```


---

## 📊 Notebook Overview

The Jupyter Notebook (`expense_analysis.ipynb`) covers:

- Loading and cleaning expense data
- Monthly and category-wise spending breakdown
- Trend analysis over time
- Visual summaries with charts

---



---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---
