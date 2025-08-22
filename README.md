# E-Commerce Sales Dashboard  

This is an **interactive sales dashboard** built using **Streamlit** and **Plotly**.  
It allows users to visualize and analyze **e-commerce sales data** with filters, KPIs, and charts — all in one place.  

---

## 🚀 Features  
- **KPIs (Key Performance Indicators)**  
  - Total Sales  
  - Total Profit  
  - Total Orders  
  - Average Order Value  

- **Filters**  
  - Year  
  - Month  
  - Category  
  - Sales Channel  
  - State  

- **Visualizations**  
  - Sales Trend Over Time  
  - Sales by Category  
  - Profit by State (Map)  
  - Sales vs Profit Comparison  

---

## 🛠️ Tech Stack  
- **Python**  
- **Streamlit** → For interactive web app  
- **Pandas** → For data processing  
- **Plotly** → For interactive charts  
- **Altair / Matplotlib (optional)** → For additional plots  

---

## 📂 Project Structure  
```
E_commerce_project/
│-- dashboard.py        # Main Streamlit dashboard app
│-- clean_sales.csv       # Dataset
│-- requirements.txt    # Dependencies
│-- README.md           # Project documentation
```

---

## ▶️ How to Run  

1. Clone the repository  
   ```bash
   git clone https://github.com/your-username/e-commerce-dashboard.git
   cd ecommerce-dashboard
   ```

2. Install dependencies  
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Streamlit app  
   ```bash
   streamlit run dashboard.py
   ```

4. Open in browser → [http://localhost:8501](http://localhost:8501)  

---

## 📊 Demo Preview  
Example view of the dashboard:  

- KPIs on left  
- Filter panel on right  
- Charts in grid layout  

---

## ✅ Future Improvements  
- Add more filters (City, Fulfilment, Courier Status)  
- Export filtered data as CSV  
- Deploy on **Streamlit Cloud / Heroku**  

---


