import streamlit as st
import streamlit.components.v1 as components

# --------------------------------
# PAGE
# --------------------------------
st.set_page_config(page_title="Momentum Car", layout="wide")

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
# SPEED CONTROL
# --------------------------------
# Higher velocity = faster road movement

road_speed = max(0.5, 5 - velocity / 20)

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
    height:260px;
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
    width:200%;
    height:10px;

    background: repeating-linear-gradient(
        to right,
        white 0px,
        white 40px,
        transparent 40px,
        transparent 80px
    );

    animation: roadMove {road_speed}s linear infinite;
}}

.car {{
    position:absolute;
    bottom:35px;
    left:45%;
    font-size:90px;
}}

@keyframes roadMove {{

    from {{
        transform: translateX(0);
    }}

    to {{
        transform: translateX(-50%);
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
# SHOW COMPONENT
# --------------------------------
components.html(html_code, height=270)

# --------------------------------
# EXPLANATION
# --------------------------------
st.write("## Explanation")

st.write(f"""
- Mass = {mass} kg
- Velocity = {velocity} m/s
- Momentum = {momentum}

### Visual Behaviour
- Velocity badhegi → road fast move karega
- Car stable rahegi
- Real driving jaisa effect aayega
- Car ab back nahi jayegi
""")
