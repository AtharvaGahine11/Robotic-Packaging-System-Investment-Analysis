import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Robotic Packaging Dashboard", layout="wide")

st.title("🤖 Robotic Packaging System Investment Dashboard")

st.markdown("Analyze whether investing in robotic packaging is profitable.")

st.sidebar.header("Input Parameters")

investment = st.sidebar.number_input(
    "Initial Investment (₹)",
    value=4000000
)

units = st.sidebar.slider(
    "Units Produced",
    500,
    5000,
    1500
)

price = st.sidebar.number_input(
    "Price per Unit (₹)",
    value=100
)

production_cost_unit = st.sidebar.number_input(
    "Production Cost per Unit (₹)",
    value=50
)

operational_cost = st.sidebar.number_input(
    "Operational Cost (₹)",
    value=30000
)

defect_rate = st.sidebar.slider(
    "Defect Rate",
    0.0,
    0.1,
    0.05
)

risk = st.sidebar.selectbox(
    "Risk Preference",
    ["No Loss Allowed", "Accept Small Initial Loss", "Long-Term Investor"]
)

revenue = units * price

production_cost = units * production_cost_unit

defect_loss = revenue * defect_rate

profit = revenue - production_cost - operational_cost - defect_loss

roi = profit / investment

break_even = investment / profit if profit > 0 else None

col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", f"₹{revenue:,.0f}")
col2.metric("Production Cost", f"₹{production_cost:,.0f}")
col3.metric("Operational Cost", f"₹{operational_cost:,.0f}")

col4, col5, col6 = st.columns(3)

col4.metric("Defect Loss", f"₹{defect_loss:,.0f}")
col5.metric("Net Profit", f"₹{profit:,.0f}")
col6.metric("ROI", f"{roi:.2%}")

st.subheader("Investment Analysis")

if profit > 0:
    st.success("Recommendation: Invest in Robotic Packaging System")
else:
    if risk == "Long-Term Investor":
        st.warning("Loss initially but acceptable for long-term growth")
    else:
        st.error("Recommendation: Do Not Invest")

if break_even:
    st.write(f"Estimated Break-even Period: **{break_even:.2f} years**")

st.subheader("Revenue vs Cost Comparison")

fig, ax = plt.subplots()

labels = ["Revenue", "Production Cost", "Operational Cost", "Defect Loss"]

values = [revenue, production_cost, operational_cost, defect_loss]

ax.bar(labels, values)

st.pyplot(fig)

st.subheader("Profit Simulation")

simulation_units = np.arange(500, 5000, 200)

profits = []

for u in simulation_units:
    rev = u * price
    cost = u * production_cost_unit
    loss = rev * defect_rate
    p = rev - cost - operational_cost - loss
    profits.append(p)

fig2, ax2 = plt.subplots()

ax2.plot(simulation_units, profits)

ax2.set_xlabel("Units Produced")
ax2.set_ylabel("Profit")

st.pyplot(fig2)

st.subheader("Business Insight")

st.write(
"""
Robotic automation improves production speed and reduces packaging errors.

Benefits include:

• Increased production capacity  
• Reduced labor costs  
• Improved packaging quality  
• Higher customer satisfaction  

If profit remains positive and ROI is acceptable, the investment is recommended.
"""
)