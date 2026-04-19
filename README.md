# 📊 Poll Results Visualizer

A complete **industry-oriented Data Analytics project** that transforms raw poll/survey data into meaningful insights using Python, visualization tools, and an interactive dashboard.

---

## 🚀 Overview

Poll Results Visualizer is designed to analyze and visualize poll or survey data efficiently. It helps convert raw responses into **clear charts, trends, and actionable insights**.

Instead of manually analyzing CSV data, this project automates:

* Data cleaning
* Vote/share calculation
* Trend analysis
* Visualization
* Insight generation

---

## 🎯 Use Cases

This project can be applied in:

* 🗳️ Election Poll Analysis
* 📊 Customer Feedback Surveys
* 👩‍💼 Employee Satisfaction Analysis
* 🛍️ Product Preference Insights
* 🎓 Student / Event Feedback

---

## ⚙️ Features

✔ Data loading from CSV / Google Forms export
✔ Data cleaning & preprocessing
✔ Vote count & percentage calculation
✔ Region-wise analysis
✔ Age-group comparison
✔ Daily response trend analysis
✔ Satisfaction score insights
✔ Feedback Word Cloud
✔ Interactive Streamlit Dashboard

---

## 🧠 Tech Stack

* **Python**
* **Pandas**
* **NumPy**
* **Matplotlib**
* **Seaborn**
* **WordCloud**
* **Streamlit**

---

## 📁 Project Structure

```
Poll-Results-Visualizer/
│
├── app/
│   └── streamlit_app.py
├── data/
│   └── poll_data.csv
├── notebooks/
├── src/
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── analysis.py
│   ├── visualization.py
│   └── insights.py
├── outputs/
├── images/
├── README.md
├── requirements.txt
└── main.py
```

---

## 🛠️ Installation

### 1️⃣ Clone the repository

```
git clone https://github.com/YOUR_USERNAME/poll-results-visualizer.git
cd poll-results-visualizer
```

### 2️⃣ Create virtual environment

```
python -m venv venv
```

### 3️⃣ Activate environment

**Windows**

```
venv\Scripts\activate
```

**Mac/Linux**

```
source venv/bin/activate
```

### 4️⃣ Install dependencies

```
pip install -r requirements.txt
```

---

## ▶️ How to Run

### Run full pipeline

```
python main.py
```

### Run dashboard

```
streamlit run app/streamlit_app.py
```

---

## 🔄 Workflow

1. Load poll data
2. Clean and preprocess
3. Analyze vote distribution
4. Generate charts
5. Extract insights
6. Save outputs
7. Launch dashboard

---

## 📸 Project Outputs

### 📊 Bar Chart - Vote Count

![Bar Chart](outputs/bar_chart_votes.png)

### 🥧 Pie Chart - Vote Share

![Pie Chart](outputs/pie_chart_share.png)

### 📍 Region-wise Analysis

![Region Chart](outputs/regionwise_stacked.png)

### 📈 Daily Trend

![Trend](outputs/daily_trend.png)

### ☁️ Feedback Word Cloud

![WordCloud](outputs/feedback_wordcloud.png)

---

## 📂 Output Files

Generated inside `outputs/`:

* cleaned_poll_data.csv
* option_share_summary.csv
* region_wise_summary.csv
* age_group_summary.csv
* daily_trend_summary.csv
* satisfaction_summary.csv
* insights.txt

---

## 📊 Sample Insights

* Most preferred option based on votes
* Percentage share of each option
* Region-based preference differences
* Daily response trends
* Customer feedback patterns

---

## 📱 Streamlit Dashboard

Interactive dashboard includes:

* Filters (Region, Age Group)
* Data preview
* Charts & trends
* Word cloud visualization

---

## 💡 Why This Project Matters

This project demonstrates:

✔ Real-world data handling
✔ Data cleaning skills
✔ Visualization expertise
✔ Analytical thinking
✔ Dashboard development

Perfect for:

* Data Analyst roles
* Business Analyst roles
* QA + Data hybrid roles
* Entry-level AI/ML roles

---

## 🔮 Future Improvements

* Live Google Forms integration
* Real-time polling system
* Sentiment analysis on feedback
* Plotly interactive dashboards
* API integration
* Power BI version

---

