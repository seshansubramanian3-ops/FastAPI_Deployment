# Monitoring Plan: Churn Prediction Model

**Last Updated:** June 16, 2026  
**Model Version:** LightGBM v1.0  
**Environment:** Production

---

## 1. Data Drift Monitoring

### What to Track
Monitor changes in input data distribution that signal the model may need retraining.

| Metric | Threshold | Check Frequency | Action |
|---|---|---|---|
| **Feature Mean Shift** | >10% change from baseline | Daily | Alert, investigate |
| **Feature Distribution (KL-Divergence)** | >0.05 | Daily | Alert, log in monitoring dashboard |
| **Missing Value Rate** | >5% | Daily | Flag data quality issue |
| **Out-of-Range Values** | >2% | Daily | Check for data pipeline errors |
| **New Categories** | Any | Daily | Update encoding schema |

### How to Detect
- Compare rolling 7-day window vs. baseline (first 30 days of deployment)
- Track min/max/median for all numeric features
- Monitor for new categorical values not seen during training

### Example Alert
*Alert:* Sessions feature mean dropped from -0.02 to -0.35 (1650% increase in inactivity signal) → **Investigate if platform maintenance caused reduced engagement**

---

## 2. Prediction Distribution Monitoring

### What to Track
Monitor the distribution of churn probability scores to detect model behavior changes.

| Metric | Baseline | Alert Threshold | Check Frequency |
|---|---|---|---|
| **Mean Churn Probability** | 0.35 (35%) | >0.45 or <0.25 | Daily |
| **% Customers >40% Churn Score** | 25-30% | >40% or <15% | Daily |
| **% Customers >60% Churn Score** | 5-8% | >12% or <2% | Daily |
| **Prediction Std Dev** | 0.22 | <0.15 or >0.30 | Weekly |

### Why This Matters
- High shift → Model predicting everyone will churn (false positives surge)
- Low shift → Model becoming too conservative (missing true churners)
- Uniform distribution → Model broken/miscalibrated

### Example Alert
*Alert:* Mean prediction jumped to 0.52 (52% avg churn score) vs. 0.35 baseline → **Check if distress flag coding changed in data pipeline**

---

## 3. Business Outcomes Monitoring

### What to Track
Measure if model predictions actually lead to better retention.

| KPI | Target | Current | Frequency | Owner |
|---|---|---|---|---|
| **Retention Rate (Flagged Customers)** | Save 15-20% of predicted churners | TBD | Weekly | Retention Manager |
| **Campaign ROI** | $3 saved per $1 spent | TBD | Weekly | Marketing Ops |
| **Model Precision (Realized)** | ≥70% | TBD | Weekly | Data Science |
| **False Positive Cost** | <$10K/month | TBD | Monthly | Finance |
| **Customers Saved (Revenue)** | >$150K/quarter | TBD | Quarterly | Finance |
| **Campaign Response Rate** | ≥30% | TBD | Weekly | Retention Manager |

### Tracking Method
- **Tag predictions:** Each API call logs prediction ID + customer ID + timestamp
- **Match outcomes:** After 60 days, check if predicted churner actually churned
- **Calculate metrics:** Precision = (True Positives) / (True Positives + False Positives)

### Example KPI Dashboard
```
Week of June 16, 2026:
- Predicted 2,500 customers as high-risk (>40%)
- 1,875 received retention offer
- 1,800 actually would have churned without offer (saved)
- Realized Precision: 96% (better than baseline 75%)
- Campaign Cost: $56K
- Revenue Saved: $210K (High-value customers retained)
- ROI: 3.75x
```

---

## 4. API Errors & Availability Monitoring

### What to Track
Monitor API health to ensure predictions are available when needed.

| Metric | Alert Threshold | Check Frequency | Action |
|---|---|---|---|
| **API Uptime** | <99.0% | Continuous | Page on-call engineer |
| **Response Time (p95)** | >2 seconds | Every 5 min | Alert if sustained >5 min |
| **Error Rate** | >1% of requests | Every minute | Stop routing traffic, trigger fallback |
| **Model Load Failures** | >0 | On startup | Block deployment, alert team |
| **Prediction NaN Rate** | >0.1% | Hourly | Investigate missing data |

### Error Categories

| Error Type | Cause | Resolution |
|---|---|---|
| **4xx Errors** | Bad request (missing fields, wrong format) | Check API schema compliance |
| **5xx Errors** | Model inference failure | Restart API, check for resource issues |
| **Timeout Errors** | Slow model inference | Scale horizontally, optimize features |
| **NaN Output** | Missing/corrupted input features | Validate data pipeline |

### Example Alerting
```
ALERT: API error rate 5% (should be <1%)
- Timestamp: 2026-06-16 14:30:00
- Errors: 125 failed predictions out of 2,500 requests
- Top Error: KeyError on 'sessions_30d' (feature missing from input)
- Action: Check data pipeline, restart API, resume monitoring
```

---

## 5. Retraining Triggers

### Automatic Retraining

| Trigger | Condition | Frequency |
|---|---|---|
| **Scheduled Retraining** | Retrain on latest 3 months of data | Quarterly (every 90 days) |
| **Data Drift Alert** | Feature mean shift >15% | Within 48 hours |
| **Precision Degradation** | Realized precision drops <60% | Within 1 week |
| **Prediction Distribution Shift** | Mean churn score >0.50 or <0.20 | Within 1 week |

### Manual Retraining (Decision Required)

| Scenario | Decision Maker | Timeline |
|---|---|---|
| **Major system change** (e.g., new product, pricing change) | Product Lead + Data Science | Within 2 weeks |
| **Competitor event** (new entrant, price war) | Leadership + Data Science | Within 48 hours |
| **Seasonal pattern detected** (Q4 surge in churn) | Retention Manager + Data Science | Before season starts |
| **Business rule change** (new loyalty tiers, offers) | Product + Data Science | Within 1 week |

### Retraining Checklist
- [ ] Validate new training data (no data quality issues)
- [ ] Check feature distributions match current data
- [ ] Train on 60% data, validate on 20%, test on 20%
- [ ] Compare new model precision/recall to current model
- [ ] Only deploy if precision ≥70% AND recall ≥85%
- [ ] A/B test new model (shadow mode) for 1 week before full rollout

---

## 6. Monitoring Dashboard Requirements

### Real-time Dashboard (Updated Every Hour)

**Section 1: Model Health**
- API uptime status
- Response time (p50, p95, p99)
- Error rate trend
- Predictions processed (last 24h, 7d, 30d)

**Section 2: Data Quality**
- Feature mean/std deviation (current vs. baseline)
- Missing value rate
- Out-of-range values count
- Data freshness (hours since last update)

**Section 3: Prediction Metrics**
- Mean churn probability (current)
- % Customers flagged (>40%)
- % High-risk customers (>60%)
- Prediction distribution chart (histogram)

**Section 4: Business KPIs**
- Customers saved this week (count)
- Revenue protected ($ amount)
- Campaign ROI trend (last 4 weeks)
- Retention rate for flagged customers

**Section 5: Alerts**
- Data drift detected: YES/NO
- Precision degradation: YES/NO
- API errors: YES/NO
- Action recommended: [if any]

---

## 7. Responsible Use Guidelines

### ✅ **DO USE** the Model For:

1. **Proactive Outreach**
   - Identify at-risk customers for retention campaigns
   - Personalized offers based on churn probability tier
   - VIP teams reach out to Gold/Platinum tier churners

2. **Resource Allocation**
   - Prioritize limited retention budget to highest-risk customers
   - Allocate support team capacity based on churn risk
   - Schedule proactive calls for top 100 highest-risk customers

3. **Campaign Timing**
   - Send retention offers 60 days before predicted churn
   - A/B test offer types (discount vs. loyalty reward vs. support)
   - Track which offers work best by customer segment

4. **Product Insights**
   - Identify product gaps causing churn (e.g., high return rates)
   - Feed back into product roadmap planning
   - Monitor which features correlate with churn

### ❌ **DO NOT USE** the Model For:

1. **Automated Action Without Review**
   - ❌ Never auto-terminate accounts based on churn prediction
   - ❌ Never auto-reduce customer support based on low churn score
   - ❌ Never share high churn scores directly with customers

2. **Discriminatory Decisions**
   - ❌ Don't make credit/pricing decisions based solely on churn model
   - ❌ Don't discriminate based on age/demographics implied by model
   - ❌ Don't deny service to high-churn-risk customers

3. **Accountability Avoidance**
   - ❌ Don't hide customer issues behind "model said they'll churn anyway"
   - ❌ Don't use model as excuse to deprioritize support cases
   - ❌ Don't blame model for poor business decisions

4. **Reverse Engineering**
   - ❌ Don't expose model scores to external parties (competitors, partners)
   - ❌ Don't use raw predictions in customer-facing communications
   - ❌ Don't disclose model internals publicly

### Customer Communication Template

**✅ Recommended:**
> "We noticed you haven't purchased recently. We'd love to help! Here's a special 20% offer on your favorite category."

**❌ Not Recommended:**
> "Our AI system predicts you'll leave. Here's a discount code to convince you to stay."

---

## 8. Monitoring Escalation Path

### Level 1: Automated Alert (Monitoring System)
**Trigger:** Any metric threshold exceeded  
**Action:** Slack alert to #ml-alerts channel + create ticket  
**Owner:** Automated system

### Level 2: Investigation (Data Science Team)
**Trigger:** Alert not resolved in 2 hours  
**Action:** Run diagnostic queries, identify root cause  
**Timeline:** Within 24 hours  
**Owner:** On-call Data Scientist

### Level 3: Mitigation (Data Science + Engineering)
**Trigger:** Issue confirmed, affecting business metrics  
**Action:** Deploy hotfix, rollback, or retrain model  
**Timeline:** Within 4 hours for critical issues  
**Owner:** Data Science Lead + ML Engineer

### Level 4: Post-Mortem (Leadership Review)
**Trigger:** Issue impacted production for >4 hours  
**Action:** RCA (Root Cause Analysis), prevent recurrence  
**Timeline:** Within 1 week  
**Owner:** Data Science Lead + Engineering Manager

---

## 9. Monitoring Contacts

| Role | Name | On-Call | Escalation |
|---|---|---|---|
| **ML Engineer** | [Name] | Yes | API/deployment issues |
| **Data Scientist** | [Name] | Yes | Model/prediction issues |
| **Data Platform** | [Name] | No | Data quality issues |
| **Retention Manager** | [Name] | No | Business impact questions |
| **Product Lead** | [Name] | No | Product-related questions |

### Slack Channels
- `#ml-alerts` – Automated monitoring alerts
- `#ml-oncall` – On-call engineer discussions
- `#churn-model` – General model discussion
- `#retention-analytics` – Business outcomes reporting

---

## 10. Success Metrics (First 90 Days)

| Milestone | Target | Status |
|---|---|---|
| **Model uptime** | ≥99% | 🔄 Pending |
| **API errors** | <0.5% of requests | 🔄 Pending |
| **Data quality** | Zero drift alerts | 🔄 Pending |
| **Retention saved** | 15-20% of flagged customers | 🔄 Pending |
| **Revenue impact** | >$200K saved | 🔄 Pending |
| **Campaign ROI** | ≥3:1 | 🔄 Pending |
| **Model precision** | ≥70% (realized) | 🔄 Pending |

---

## 11. Quarterly Review Schedule

**Every 90 days (March 16, June 16, Sept 16, Dec 16):**

1. **Performance Review**
   - Actual retention rate vs. target
   - Revenue impact analysis
   - Precision/recall measurements

2. **Data Drift Assessment**
   - Feature distribution changes
   - New patterns in customer behavior
   - Retraining necessity decision

3. **Business Impact Analysis**
   - Campaign ROI by segment (age, tier, channel)
   - False positive cost analysis
   - Missed opportunity analysis

4. **Action Plan**
   - Retrain model (if needed)
   - Adjust thresholds (if needed)
   - Feature engineering roadmap
   - Stakeholder updates

---

**Next Review Date:** September 16, 2026

