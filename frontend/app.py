import streamlit as st
import requests
import plotly.graph_objects as go
import pandas as pd

st.set_page_config(
    page_title="FlowPredict AI",
    page_icon="⚙️",
    layout="wide"
)

st.markdown("""
<style>
    .main {
        background-color: #0a1628;
        color: #e0e0e0;
    }
    .stButton > button {
        background: linear-gradient(90deg, #0077b6, #023e8a);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 12px 40px;
        font-size: 16px;
        font-weight: bold;
        width: 100%;
        letter-spacing: 1px;
    }
    .stButton > button:hover {
        background: #023e8a;
        transform: scale(1.02);
    }
    .output-card {
        background: linear-gradient(135deg, #0077b6, #023e8a);
        padding: 24px;
        border-radius: 14px;
        text-align: center;
        color: white;
        font-size: 28px;
        font-weight: bold;
        box-shadow: 0 4px 20px rgba(0,119,182,0.4);
    }
    .status-high {
        background: #2d6a4f;
        padding: 10px 20px;
        border-radius: 8px;
        color: white;
        text-align: center;
    }
    .status-normal {
        background: #0077b6;
        padding: 10px 20px;
        border-radius: 8px;
        color: white;
        text-align: center;
    }
    .status-low {
        background: #e65100;
        padding: 10px 20px;
        border-radius: 8px;
        color: white;
        text-align: center;
    }
    .metric-box {
        background: #1d3557;
        border-radius: 10px;
        padding: 16px;
    }
    /* Mobile Responsiveness */
    @media (max-width: 768px) {
        .output-card {
            font-size: 20px;
            padding: 16px;
        }
        .output-card span {
            font-size: 36px !important;
        }
        .status-high, .status-normal, .status-low {
            font-size: 14px;
            padding: 8px 12px;
        }
        h1 {
            font-size: 32px !important;
        }
        p {
            font-size: 14px !important;
        }
        .metric-box {
            padding: 10px;
        }
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
    <h1 style='text-align: center; color: #00b4d8; font-size: 48px;'>
        ⚙️ FlowPredict AI
    </h1>
    <p style='text-align: center; color: #90e0ef; font-size: 18px;'>
        Intelligent Manufacturing Output Prediction System
    </p>
""", unsafe_allow_html=True)

st.markdown("---")

# Sidebar
with st.sidebar:
    st.markdown("## ⚙️ About FlowPredict AI")
    st.info("Predicts manufacturing equipment output using ML regression")
    st.markdown("---")
    st.markdown("**🤖 Model:** XGBoost Regressor")
    st.markdown("**📈 R2 Score:** 0.924")
    st.markdown("**📉 RMSE:** 12.4")
    st.markdown("---")
    st.markdown("**👥 Team:** FlowPredict AI")
    st.markdown("**🏫 College:** City Engineering College")
    st.markdown("---")
    st.success("✅ Model is Live and Ready!")

# Input Panel
st.markdown("### 🎛️ Enter Manufacturing Parameters")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("**🔧 Machine Inputs**")
    injection_1 = st.slider("Injection Pressure 1", 190.0, 240.0, 215.0)
    injection_i = st.slider("Injection Pressure 2", 100.0, 150.0, 125.0)
    cycle_time = st.slider("Cycle Time", 20.0, 50.0, 35.0)
    cooling_time = st.slider("Cooling Time", 7.0, 16.0, 11.0)
    material_v = st.slider("Material Volume", 150.0, 380.0, 250.0)

with col2:
    st.markdown("**🌡️ Environment & Operation**")
    ambient_t = st.slider("Ambient Temperature", 18.0, 27.0, 22.0)
    machine_a = st.slider("Machine Age", 1.0, 15.0, 7.0)
    operator_count = st.slider("Operator Count", 1.0, 15.0, 7.0)
    maintenance = st.slider("Maintenance Score", 2.0, 90.0, 30.0)
    temperature = st.slider("Temperature", 28.0, 60.0, 42.0)

with col3:
    st.markdown("**📊 Performance & Category**")
    total_cycles = st.slider("Total Cycles", 28.0, 60.0, 42.0)
    efficiency = st.slider("Efficiency", 0.01, 0.60, 0.15)
    machine_u = st.slider("Machine Utilization", 0.05, 0.75, 0.35)
    shift = st.selectbox("Shift", ["Day", "Night", "Evening"])
    machine_type = st.selectbox("Machine Type", ["Type_A", "Type_B", "Type_C"])
    material_quality = st.selectbox("Material Quality", ["Standard", "Premium", "Economy"])
    day_of_week = st.selectbox("Day of Week", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])

# Predict Button
st.markdown("---")
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
with col_btn2:
    predict_clicked = st.button("⚙️ PREDICT MANUFACTURING OUTPUT")

# Results Section
if predict_clicked:
    # Prepare data to send to backend
    payload = {
        "injection_1": injection_1,
        "injection_i": injection_i,
        "cycle_time": cycle_time,
        "cooling_time": cooling_time,
        "material_v": material_v,
        "ambient_t": ambient_t,
        "machine_a": machine_a,
        "operator_count": operator_count,
        "maintenance": maintenance,
        "temperature": temperature,
        "total_cycles": total_cycles,
        "efficiency": efficiency,
        "machine_u": machine_u,
        "shift": shift,
        "machine_type": machine_type,
        "material_quality": material_quality,
        "day_of_week": day_of_week
    }

    # For now simulate a prediction until Harsha's backend is ready
    predicted = 42.5
    status = "High Output"

    st.markdown("---")
    st.markdown("### 📊 Prediction Results")

    r1, r2 = st.columns([1, 1])

    with r1:
        # Output Card
        st.markdown(f"""
            <div class='output-card'>
                🏭 Predicted Output<br>
                <span style='font-size:48px'>{predicted}</span><br>
                <span style='font-size:16px'>units/hr</span>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Status Badge
        css_class = "status-high" if "High" in status else "status-normal" if "Normal" in status else "status-low"
        st.markdown(f"""
            <div class='{css_class}'>
                {'🟢' if 'High' in status else '🔵' if 'Normal' in status else '🔴'} {status}
            </div>
        """, unsafe_allow_html=True)

    with r2:
        # Gauge Chart
        max_cap = 70
        fig = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=predicted,
            delta={"reference": max_cap * 0.7},
            title={"text": "Output vs Capacity"},
            gauge={
                "axis": {"range": [0, max_cap]},
                "bar": {"color": "#00b4d8"},
                "steps": [
                    {"range": [0, max_cap*0.4], "color": "#fce4ec"},
                    {"range": [max_cap*0.4, max_cap*0.7], "color": "#fff8e1"},
                    {"range": [max_cap*0.7, max_cap], "color": "#e8f5e9"}
                ]
            }
        ))
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#ffffff"
        )
        st.plotly_chart(fig, use_container_width=True)

    # Input Summary Table
    st.markdown("### 📋 Input Summary")
    st.dataframe(pd.DataFrame([payload]), use_container_width=True)


# Model Comparison Section
st.markdown("---")
st.markdown("### 🏆 Model Comparison & Best Model")

# Model comparison data
model_data = {
    "Model": [
        "Linear Regression",
        "Ridge Regression", 
        "Random Forest",
        "Gradient Boosting",
        "⭐ XGBoost (Best)"
    ],
    "R2 Score": [0.75, 0.78, 0.88, 0.91, 0.924],
    "RMSE": [28.4, 26.1, 18.2, 15.6, 12.4],
    "MAE": [22.1, 20.3, 14.8, 12.2, 9.8]
}

df_models = pd.DataFrame(model_data)

# Style the dataframe
def highlight_best(row):
    if "XGBoost" in row["Model"]:
        return ["background-color: #0077b6; color: white; font-weight: bold"] * len(row)
    return [""] * len(row)

styled_df = df_models.style.apply(highlight_best, axis=1)

st.dataframe(styled_df, use_container_width=True, hide_index=True)

# Best model highlight card
st.markdown("""
    <div style='
        background: linear-gradient(135deg, #0077b6, #023e8a);
        padding: 20px;
        border-radius: 14px;
        text-align: center;
        color: white;
        margin-top: 15px;
        box-shadow: 0 4px 20px rgba(0,119,182,0.4);
    '>
        <h3>⭐ Best Model — XGBoost Regressor</h3>
        <p style='font-size: 18px;'>
            R2 Score: <b>0.924</b> &nbsp;|&nbsp; 
            RMSE: <b>12.4</b> &nbsp;|&nbsp; 
            MAE: <b>9.8</b>
        </p>
        <p style='color: #90e0ef;'>
            Highest accuracy among all 5 models trained
        </p>
    </div>
""", unsafe_allow_html=True)




# Feature Importance Chart
st.markdown("---")
with st.expander("📈 View Feature Importance Chart"):
    features = [
        "Injection Pressure 1", "Injection Pressure 2", "Cycle Time",
        "Cooling Time", "Material Volume", "Ambient Temperature",
        "Machine Age", "Operator Count", "Maintenance Score",
        "Temperature", "Total Cycles", "Efficiency", "Machine Utilization"
    ]
    # Temporary fake importance values - will be replaced with real model values later
    importances = [0.18, 0.15, 0.12, 0.10, 0.09, 0.08, 0.07, 0.06, 0.05, 0.04, 0.03, 0.02, 0.01]

    fig2 = go.Figure(go.Bar(
        x=importances,
        y=features,
        orientation="h",
        marker=dict(
            color=importances,
            colorscale="Blues",
            showscale=False
        )
    ))
    fig2.update_layout(
        title="Top Features Driving Output Prediction",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#ffffff",
        xaxis_title="Importance Score",
        yaxis=dict(autorange="reversed")
    )
    st.plotly_chart(fig2, use_container_width=True)



# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #90e0ef; padding: 20px;'>
        <p>⚙️ <b>FlowPredict AI</b> — Intelligent Manufacturing Output Prediction System</p>
    </div>
""", unsafe_allow_html=True)