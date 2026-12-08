# PulseFit: Business Intelligence Storytelling & Insights (Week 4)

This report presents the final analytical narrative for the PulseFit gym network, summarizing performance trends and strategic opportunities identified through our BI solution.

---

## 📖 1. The Narrative: From Data to Value
PulseFit entered this project with a challenge common to Tunisian fitness chains: high membership turnover and inconsistent engagement across branches. By building a unified **Star Schema** and **Power BI Dashboard**, we have transformed raw activity logs into a clear operational roadmap.

## 📈 2. Key Performance Insights

> Figures below come from the cleaned data (`data/processed/`) that the dashboard loads. The data is
> synthetic: it was generated with `week 1/generate_raw_data.py`, so the patterns are illustrative.

### 💰 Financial Performance (Revenue)
*   **Total Revenue**: 302,550 TND across 1,033 clean payments (2022 to mid-2025).
*   **Trend**: yearly revenue grows from 44,940 TND (2022) to 109,320 TND (2023) and 114,930 TND (2024). 2025 is a partial year (33,360 TND). Month-to-month the line is noisy.
*   **Branches**: **Sousse Corniche** leads (74,930 TND), then Sfax Center (61,450), Tunis Lake (60,970), Bizerte Port (55,820) and Nabeul Plage (49,380).
*   **Concentration**: Annual memberships bring **50.5%** of revenue from only 18.5% of payments; Annual and 6-Month together bring about **81%**. Monthly, Student and VIP add up to under 20%, so long plans carry the business.

### 👥 Members
*   **Base**: 352 members after cleaning (500 raw): 212 Active, 73 Cancelled, 67 Expired, so about 60% are active.
*   **Membership mix**: close to even across VIP, 6-Month, Student, Monthly and Annual (type casing is now normalized in Power Query).

### 👥 Activity (Members & Activity page)
*   **Visits**: 1,415 clean visits (222 in 2022, 492 in 2023, 490 in 2024, 211 in 2025), about 4.1 per member, spread evenly from 06:00 to 21:00; there is no clear peak hour.
*   **Bookings**: 837 class bookings: 580 Attended, 162 Confirmed, 95 No-show (11.4% no-shows).
*   **Branch scorecard**: **Nabeul Plage** has the weakest engagement: 51% of its members are active (60% overall) and it earns 726 TND per member (890 overall). **Sfax Center** has the most no-shows (16.1%), almost twice Sousse Corniche and Tunis Lake (8.8% each). Sousse Corniche earns the most per member (999 TND).

## 🚀 3. Next Steps
1.  Relate bookings to the date table (they only use an auto date table today).
2.  Compute churn from membership dates rather than the status column, to study retention over time.
3.  Look into Nabeul Plage's low active rate and Sfax Center's no-shows (e.g. booking reminders).

---

## 🎬 4. Final Storytelling Summary
Through this BI implementation, PulseFit has moved from **reactive management** to **proactive growth**. We no longer just "run a gym"; we manage a data-driven ecosystem where every visit is a signal and every payment is an investment in long-term health and profitability.