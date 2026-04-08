# 🚀 Job Market Trend Analyzer

🚀 Built an end-to-end data pipeline and dashboard to analyze real-time job market trends for Data Analytics roles.

---

## 📌 Project Summary

This project collects job postings from online sources, extracts key skills (such as SQL, Python, Excel, Power BI), and identifies trending technologies in the data analytics job market.

It also features an **interactive dashboard** to visualize insights and explore demand for different skills.

---

## 🎯 Key Highlights

* 📊 Scraped job data using Python and APIs
* 🔍 Extracted in-demand skills from job listings
* 🗄️ Stored structured data in SQLite database
* 📈 Analyzed top trending skills over the last 30 days
* 🖥️ Built an interactive dashboard using Streamlit

---

## 🛠️ Tech Stack

* **Python**
* **Requests & BeautifulSoup** (Web Scraping)
* **SQLAlchemy & SQLite** (Database)
* **Pandas** (Data Processing)
* **Streamlit** (Dashboard & Visualization)

---

## 📁 Project Structure

```
job_trend_scraper/
│
├── scraper/        # Data scraping logic
├── parser/         # Skill extraction module
├── database/       # Database setup (SQLite + SQLAlchemy)
├── pipeline/       # Pipeline execution
├── analysis/       # Trend analysis scripts
├── data/           # Exported datasets (CSV)
├── app.py          # Streamlit dashboard
├── requirements.txt
└── README.md
```

---

## 📊 Sample Insights

### 🔥 Top Skills (Last 30 Days)

| Skill            | Count |
| ---------------- | ----- |
| Excel            | 6     |
| SQL              | 4     |
| Python           | 3     |
| Data Analysis    | 2     |
| Machine Learning | 1     |

---

## 📸 Dashboard Preview
<img width="940" height="474" alt="image" src="https://github.com/user-attachments/assets/b45a1411-9f9f-4656-a769-64b533ac91d0" />

* 📊 Skill demand chart
  <img width="940" height="481" alt="image" src="https://github.com/user-attachments/assets/b3d7ee9c-8856-484a-875f-8cf938c97fb9" />

* 🎯 Filtered job results
  <img width="940" height="479" alt="image" src="https://github.com/user-attachments/assets/a6af5430-6a17-4953-a134-1ec077a280f7" />
  <img width="940" height="464" alt="image" src="https://github.com/user-attachments/assets/6297a6c9-5031-47cb-856f-9bf63db600f3" />

---

## ▶️ How to Run the Project

### 1️⃣ Clone Repository

```
git clone https://github.com/your-username/job-market-trend-analyzer.git
cd job-market-trend-analyzer
```

### 2️⃣ Create Environment

```
conda create -n job_scraper python=3.10
conda activate job_scraper
```

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

### 4️⃣ Run Data Pipeline

```
python -m pipeline.run_pipeline
```

### 5️⃣ Launch Dashboard

```
streamlit run app.py
```

---

## 📈 Key Insights from Analysis

* Excel remains highly demanded for entry-level roles
* SQL is a core requirement across most job postings
* Python demand is increasing in analytics roles
* Machine Learning is emerging in advanced roles

---

## 🚀 Future Enhancements

* ⏱️ Automate daily data collection
* 📊 Advanced dashboard (filters, KPIs)
* ☁️ Deploy dashboard on cloud
* 🌍 Expand to multiple job platforms

---

## 👨‍💻 Author

**Venkatesh Metan**
Aspiring Data Analyst | Python | SQL | Data Visualization

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!
