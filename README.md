# AI Business Dashboard
A fully interactive **business analytics dashboard** that provides real-time insights into sales performance, revenue, and profit using data visualization and AI-generated recommendations.

**Live App:**
https://ai-business-dashboard-shreyagupta.streamlit.app


## Features

* **Sales Trend Analysis**
  Visualizes monthly sales performance over time.

* **Key Performance Indicators (KPIs)**
  Displays total revenue, profit, and top-performing category.

* **Dynamic Filtering**
  Filter data by **Region** and **Category** for focused insights.

* **AI-Generated Insights**
  Automatically generates business recommendations using an AI model based on selected data.

* **Interactive Visualizations**
  Built using Plotly for responsive and clean charts.

---

## Tech Stack

* **Frontend & App Framework:** Streamlit
* **Data Processing:** Pandas
* **Visualization:** Plotly
* **AI Integration:** OpenAI API
* **Version Control:** Git & GitHub

---

## How It Works

1. Raw sales data is loaded and processed using Pandas
2. KPIs are calculated dynamically based on filters
3. Visualizations update in real-time
4. AI model analyzes KPIs and generates insights


## Installation (Run Locally)

```bash
git clone https://github.com/shreya-osr5513/AI-Business-Dashboard.git
cd AI-Business-Dashboard
pip install -r requirements.txt
streamlit run app.py
```

## Environment Variables
Create a `.streamlit/secrets.toml` file:

```toml
OPENAI_API_KEY = "your_api_key_here"
```

## Deployment
Deployed using **Streamlit Cloud** for instant access and sharing.

## Future Enhancements

* Advanced forecasting (ML models)
* Real-time database integration
* Workflow automation using n8n
* User authentication system

## 👩‍💻 Author

**Shreya Gupta**

* GitHub: https://github.com/shreya-osr5513

---

## If you like this project

Give it a star ⭐ on GitHub — it really helps!
