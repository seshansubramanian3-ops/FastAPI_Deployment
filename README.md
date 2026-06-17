# 🚀 Customer Churn Prediction API (FastAPI + LightGBM)

This project is a FastAPI-based machine learning service that predicts customer churn using a trained LightGBM model along with preprocessing artifacts.

---

## 📁 Project Structure

app/
- main.py
- test_api.py
- Light_GBM_model.pkl
- standard_scaling.pkl
- ordinal_encoding.pkl

---

## ⚙️ Install Dependencies

pip install fastapi uvicorn pandas numpy scikit-learn pyngrok

---

## ☁️ Run in Google Colab

!python test_api.py

This will:
- Start FastAPI server
- Create public ngrok URL
- Expose API for testing

---

## ▶️ Run Locally (GitHub Clone)

cd deployment/app  
uvicorn main:app --host 0.0.0.0 --port 8000  

Open browser:
http://127.0.0.1:8000/docs

---

## 📡 API Endpoints

GET /healthcheckpoint  
POST /customer_churn_prediction  

---

## 📥 Sample Input (POST)

{
  "city_tier": "Tier 1",
  "age_group": "25-34",
  "acquisition_channel": "Google Search",
  "loyalty_tier": "Gold",
  "Account_Age_Status": 24,
  "manual_priority_bucket": "medium",
  "sessions_30d": 18,
  "product_views_30d": 45,
  "cart_adds_30d": 6,
  "wishlist_adds_30d": 3,
  "abandoned_carts_30d": 2,
  "email_opens_30d": 12,
  "campaign_clicks_30d": 5,
  "last_visit_days_ago": 3,
  "most_preferred_category": "Skin Care",
  "gross_amount_last_7_months": 12500.75,
  "previous_7_months_total_orders": 8,
  "Return_Rate_7_months": "0-50%",
  "Customer_rating_7_months": "satisfied customer",
  "Discount_7_Months": "10-30%",
  "ticket_count_90d": 1,
  "avg_ticket_resolution_hrs_last_90d": 4.5,
  "distress_flag": "Positive experience",
  "Recency": 7
}

---

## 📤 Output

{
  "churn_probability": 0.42,
  "predicted_class": 0,
  "risk": "Medium Risk customer"
}

---

## 👨‍💻 Author

FastAPI + LightGBM ML Project