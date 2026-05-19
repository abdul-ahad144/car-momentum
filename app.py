import streamlit as st
import time

# --------------------------------
# PAGE
# --------------------------------
st.set_page_config(page_title="Momentum Car", layout="wide")

st.title("🚗 Momentum Visualisation")

# --------------------------------
# SIDEBAR
# --------------------------------
mass = st.sidebar.slider("Mass (kg)", 100, 5000, 1000)

velocity = st.sidebar.slider("Velocity (m/s)", 1, 100, 20)

# --------------------------------
# MOMENTUM
# --------------------------------
momentum = mass * velocity

st.latex("p = mv")

st.subheader(f"Momentum = {momentum} kg·m/s")

# --------------------------------
# SPEED + DISTANCE
# --------------------------------
speed_delay = max(0.01, 0.15 - velocity / 1000)

distance = min(80, int(momentum / 1000))

# --------------------------------
# EMPTY CONTAINER
# --------------------------------
car_area = st.empty()

# --------------------------------
# ANIMATION
# --------------------------------
for i in range(distance):

    html_code = f"""
    <div style="
        position:relative;
        width:100%;
        height:200px;
        background:#87CEEB;
        border-radius:10px;
        overflow:hidden;
    ">

        <!-- Road -->
        <div style="
            position:absolute;
            bottom:0;
            width:100%;
            height:80px;
            background:#444;
        ">
        </div>

        <!-- Road Lines -->
        <div style="
            position:absolute;
            bottom:35px;
            width:100%;
            height:10px;
            background: repeating-linear-gradient(
                to right,
                white 0px,
                white 40px,
                transparent 40px,
                transparent 80px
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
    """

    # IMPORTANT
    car_area.markdown(html_code, unsafe_allow_html=True)

    time.sleep(speed_delay)

# --------------------------------
# EXPLANATION
# --------------------------------
st.write("### Explanation")

st.write(f"""
- Mass = {mass} kg
- Velocity = {velocity} m/s
- Momentum = {momentum}

Velocity badhegi to car fast chalegi.

Mass aur velocity dono badhenge to momentum bhi badhega.
""")
