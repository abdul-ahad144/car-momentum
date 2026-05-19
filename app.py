import streamlit as st
import time

# -----------------------------------
# PAGE CONFIG
# -----------------------------------
st.set_page_config(page_title="Momentum Car Animation", layout="wide")

st.title("🚗 Momentum Visualisation")

st.write("Mass (m) aur Velocity (v) change karo aur car ka motion dekho.")

# -----------------------------------
# SIDEBAR
# -----------------------------------
st.sidebar.header("Controls")

mass = st.sidebar.slider("Mass (kg)", 100, 5000, 1000, 100)

velocity = st.sidebar.slider("Velocity (m/s)", 1, 100, 20, 1)

# -----------------------------------
# MOMENTUM
# -----------------------------------
momentum = mass * velocity

st.latex(r"p = mv")

st.subheader(f"Momentum = {momentum} kg·m/s")

# -----------------------------------
# MOMENTUM STATUS
# -----------------------------------
if momentum < 15000:
    st.success("🟢 Low Momentum")
elif momentum < 50000:
    st.warning("🟡 Medium Momentum")
else:
    st.error("🔴 High Momentum")

# -----------------------------------
# ROAD + CAR CONTAINER
# -----------------------------------
road = st.empty()

# Animation speed
speed = max(0.01, 0.12 - (velocity / 1000))

# Travel distance
distance = min(90, int(momentum / 1000))

# -----------------------------------
# CAR ANIMATION
# -----------------------------------
for i in range(distance):

    road.markdown(
        f"""
        <div style="
            position: relative;
            width: 100%;
            height: 180px;
            background-color: #2c2c2c;
            border-radius: 15px;
            overflow: hidden;
            margin-top: 20px;
        ">

            <!-- Sky -->
            <div style="
                position:absolute;
                width:100%;
                height:80px;
                background-color:#87CEEB;
            ">
            </div>

            <!-- Road -->
            <div style="
                position:absolute;
                bottom:0;
                width:100%;
                height:100px;
                background-color:#555;
            ">
            </div>

            <!-- Road Line -->
            <div style="
                position:absolute;
                bottom:45px;
                width:100%;
                height:10px;
                background: repeating-linear-gradient(
                    to right,
                    white 0px,
                    white 50px,
                    transparent 50px,
                    transparent 100px
                );
            ">
            </div>

            <!-- Car -->
            <div style="
                position:absolute;
                left:{i}%;
                bottom:40px;
                font-size:70px;
            ">
                🚗
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

    time.sleep(speed)

# -----------------------------------
# EXPLANATION
# -----------------------------------
st.subheader("📘 Explanation")

st.write("""
- Mass increase → Momentum increase  
- Velocity increase → Momentum increase  
- Fast velocity → Car fast move karegi  
- High momentum → Car zyada distance travel karegi  
""")

# -----------------------------------
# SUPER IMPORTANT
# -----------------------------------
st.error("""
SUPER-IMPORTANT:

Momentum = Mass × Velocity

Agar:
- Mass badhega → Momentum badhega
- Velocity badhegi → Momentum badhega
""")
