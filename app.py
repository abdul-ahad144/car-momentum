import streamlit as st
import streamlit.components.v1 as components
import time

# --------------------------------
# PAGE CONFIG
# --------------------------------
st.set_page_config(page_title="Momentum Visualisation", layout="wide")

st.title("🚗 Momentum Visualisation")

# --------------------------------
# SLIDERS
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
# ANIMATION VALUES
# --------------------------------
speed = velocity * 5

# --------------------------------
# HTML + CSS + JS
# --------------------------------
html_code = f"""
<!DOCTYPE html>
<html>
<head>
<style>

.container {{
    position: relative;
    width: 100%;
    height: 250px;
    background: skyblue;
    overflow: hidden;
    border-radius: 15px;
}}

.road {{
    position: absolute;
    bottom: 0;
    width: 100%;
    height: 100px;
    background: #444;
}}

.line {{
    position: absolute;
    bottom: 45px;
    width: 100%;
    height: 10px;
    background: repeating-linear-gradient(
        to right,
        white 0px,
        white 40px,
        transparent 40px,
        transparent 80px
    );
}}

.car {{
    position: absolute;
    bottom: 35px;
    left: -100px;
    font-size: 80px;

    animation: moveCar {speed}s linear infinite;
}}

@keyframes moveCar {{
    from {{
        left: -100px;
    }}

    to {{
        left: 100%;
    }}
}}

</style>
</head>

<body>

<div class="container">

    <div class="road"></div>

    <div class="line"></div>

    <div class="car">🚗</div>

</div>

</body>
</html>
"""

# --------------------------------
# SHOW HTML
# --------------------------------
components.html(html_code, height=260)

# --------------------------------
# EXPLANATION
# --------------------------------
st.write("## Explanation")

st.write(f"""
- Mass = {mass} kg
- Velocity = {velocity} m/s
- Momentum = {momentum}

Velocity badhegi → Car fast move karegi

Mass aur velocity dono badhenge → Momentum badhega
""")
