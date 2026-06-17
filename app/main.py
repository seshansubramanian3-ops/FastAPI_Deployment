from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import numpy as np
from sklearn.preprocessing import OrdinalEncoder,StandardScaler
from pathlib import Path
import os

app=FastAPI()
import pickle

if "__file__" in globals():
    BASE_DIR = Path(__file__).resolve().parent
else:
    BASE_DIR = Path.cwd()

model = pickle.load(open(BASE_DIR / "Light_GBM_model.pkl", "rb"))
scaler = pickle.load(open(BASE_DIR / "standard_scaling.pkl", "rb"))
encoder = pickle.load(open(BASE_DIR / "ordinal_encoding.pkl", "rb"))


@app.get('/healthcheckpoint')
def health():
  return {
  'status':'healthy',
  'model_loaded':True,
   }

class customer_input(BaseModel):
  city_tier: str
  age_group:str
  acquisition_channel:str
  loyalty_tier:str
  Account_Age_Status:int
  manual_priority_bucket:str
  sessions_30d:int
  product_views_30d:int
  cart_adds_30d:int
  wishlist_adds_30d:int
  abandoned_carts_30d:int
  email_opens_30d:int
  campaign_clicks_30d:int
  last_visit_days_ago:int
  most_preferred_category:str
  gross_amount_last_7_months:float
  previous_7_months_total_orders:int
  Return_Rate_7_months:str
  Customer_rating_7_months:str
  Discount_7_Months:str
  ticket_count_90d:int
  avg_ticket_resolution_hrs_last_90d:float
  distress_flag:str
  Recency:int

# Encoding of inputs
channel_map={'Instagram':1,'Marketplace':2, 'Influencer':3,'Google Search':4,'Organic':5,'Referral':6}
city_map={'Tier 1':1,'Tier 2':2,'Tier 3':3}
preff_act_map={'Hair Care':1,'Makeup':2, 'Baby Care':3,'Skin Care':4,'Fragrance':5,'Wellness':6}
age_group={'18-24':1,'25-34':2,'35-44':3,'45+':4}

# ordinal categories order
discount_order = ['0%','0-10%','10-30%','30-50%','>50%']
customer_rating_order = ['unsatisfied Customer','No Rating','Neutral','satisfied customer']
return_order = ['0%','0-50%','>50%']
distress_order = ['Negative Experience','No Ticket Raised','Positive experience']
priority_order = ['low','medium','high']
loyalty_order = ['Regular Customer','Silver','Gold','Platinum']

def preprocess(data:customer_input):
 df=pd.DataFrame([data.dict()])
 df['acquisition_channel']=df['acquisition_channel'].map(channel_map)
 df['city_tier']=df['city_tier'].map(city_map)
 df['most_preferred_category']=df['most_preferred_category'].map(preff_act_map)
 df['age_group']=df['age_group'].map(age_group)
 columns_with_order=['distress_flag','manual_priority_bucket','Discount_7_Months','Customer_rating_7_months','Return_Rate_7_months','loyalty_tier']
 # ordinal encoding of features
 df[columns_with_order]=encoder.transform(df[columns_with_order])
 # Normalization of numerical features
 num_fea=['gross_amount_last_7_months','Recency','Account_Age_Status','sessions_30d','product_views_30d']
 df[num_fea]=scaler.transform(df[num_fea])

 return df

@app.post('/customer_churn_prediction')
def predict(data:customer_input):
 df=preprocess(data)
 y_pred_prob=model.predict_proba(df)[0][1]
 threshold=0.5
 yp=int(y_pred_prob>threshold)

 if y_pred_prob>0.8:
  risk="High risk customer"
 elif y_pred_prob>0.4 and y_pred_prob < 0.8:
  risk="Medium Risk customer"
 else:
  risk="low Risk customer"

 return {
  "churn_probability":float(y_pred_prob),
  "predicted_class":yp ,
  "risk":risk
  }

