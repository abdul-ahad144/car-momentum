import streamlit as st
import streamlit.components.v1 as components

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
# RESPONSIVE SPEED
# --------------------------------
# More velocity = less duration = faster car

animation_duration = max(1, 12 - (velocity / 10))

# --------------------------------
# HTML
# --------------------------------
html_code = f"""
<!DOCTYPE html>
<html>

<head>

<style>

body {{
    margin:0;
    overflow:hidden;
}}

.container {{
    position:relative;
    width:100%;
    height:250px;
    background:skyblue;
    border-radius:20px;
    overflow:hidden;
}}

.road {{
    position:absolute;
    bottom:0;
    width:100%;
    height:100px;
    background:#444;
}}

.lines {{
    position:absolute;
    bottom:45px;
    width:100%;
    height:10px;
    background: repeating-linear-gradient(
        to right,
        white 0px,
        white 40px,
        transparent 40px,
        transparent 80px
    );
}}

.car {{
    position:absolute;
    bottom:35px;
    left:-120px;
    font-size:80px;

    animation-name: moveForward;
    animation-duration: {animation_duration}s;
    animation-timing-function: linear;
    animation-fill-mode: forwards;
}}

@keyframes moveForward {{

    from {{
        left:-120px;
    }}

    to {{
        left:100%;
    }}
}}

</style>

</head>

<body>

<div class="container">

    <div class="road"></div>

    <div class="lines"></div>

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

### Visual Logic
- Velocity badhegi → gadi fast chalegi
- Mass badhega → momentum increase hoga
- Momentum zyada → powerful motion
""")
