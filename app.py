import streamlit as st
import time

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="Momentum Visualisation", layout="wide")

st.title("🚗 Momentum Visualisation")
st.write("Change Mass (m) and Velocity (v) to see momentum effect visually.")

# -----------------------------
# SIDEBAR CONTROLS
# -----------------------------
st.sidebar.header("Controls")

mass = st.sidebar.slider("Mass (kg)", 100, 5000, 1000, 100)

velocity = st.sidebar.slider("Velocity (m/s)", 1, 50, 10, 1)

# -----------------------------
# MOMENTUM CALCULATION
# -----------------------------
momentum = mass * velocity

st.subheader("📘 Formula")

st.latex(r"p = mv")

st.write(f"### Momentum = {momentum} kg·m/s")

# -----------------------------
# VISUAL EXPLANATION
# -----------------------------
if momentum < 10000:
    status = "🟢 Low Momentum"
elif momentum < 50000:
    status = "🟡 Medium Momentum"
else:
    status = "🔴 High Momentum"

st.write(f"## {status}")

# -----------------------------
# ROAD AREA
# -----------------------------
road = st.empty()

# Speed control
delay = max(0.01, 0.1 - (velocity / 600))

# Distance based on momentum
distance = min(100, int(momentum / 1000))

# -----------------------------
# CAR ANIMATION
# -----------------------------
for i in range(distance):

    road.markdown(
        f"""
        <div style="
            position: relative;
            width: 100%;
            height: 120px;
            background-color: #444;
            border-radius: 10px;
            overflow: hidden;
        ">

            <!-- Road Line -->
            <div style="
                position: absolute;
                top: 55px;
                width: 100%;
                height: 10px;
                background: repeating-linear-gradient(
                    to right,
                    white 0px,
                    white 40px,
                    transparent 40px,
                    transparent 80px
                );
            "></div>

            <!-- Car -->
            <div style="
                position: absolute;
                left: {i}%;
                top: 30px;
                font-size: 50px;
                transition: 0.05s;
            ">
                🚗
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    time.sleep(delay)

# -----------------------------
# EXPLANATION
# -----------------------------
st.subheader("📖 Explanation")

st.write("""
- More Mass → More Momentum  
- More Velocity → More Momentum  
- Faster velocity makes car move faster visually  
- Bigger momentum makes car travel longer distance  
""")

# -----------------------------
# SUPER IMPORTANT
# -----------------------------
st.error("""
SUPER-IMPORTANT:

Momentum = Mass × Velocity

If:
- Mass increases → Momentum increases
- Velocity increases → Momentum increases
""")
