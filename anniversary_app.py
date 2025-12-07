import streamlit as st
from datetime import date

# ---------- BASIC PAGE CONFIG ----------
st.set_page_config(
    page_title="Happy Marriage Anniversary Di & Jija",
    page_icon="💖",
    layout="wide"
)

# ---------- CUSTOM CSS FOR ANIMATION ----------
css = """
<style>
/* Remove default padding */
main .block-container {
    padding-top: 0rem;
    padding-bottom: 0rem;
}

/* Hide Streamlit branding/menu */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

/* Background gradient animation */
.stApp {
    background: linear-gradient(-45deg, #ff9a9e, #fecfef, #f6d365, #fda085);
    background-size: 400% 400%;
    animation: gradientBG 15s ease infinite;
    font-family: "Poppins", system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}

@keyframes gradientBG {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

/* Center card */
.anniversary-card {
    position: relative;
    max-width: 700px;
    margin: 8vh auto 4vh auto;
    padding: 40px 32px;
    text-align: center;
    border-radius: 24px;
    background: rgba(255, 255, 255, 0.15);
    box-shadow: 0 20px 50px rgba(0,0,0,0.25);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 1px solid rgba(255,255,255,0.4);
    color: #ffffff;
}

.anniversary-title {
    font-size: 2.6rem;
    font-weight: 700;
    letter-spacing: 1px;
    margin-bottom: 0.5rem;
}

.anniversary-names {
    font-size: 2rem;
    font-weight: 700;
    margin-bottom: 1rem;
}

.anniversary-message {
    font-size: 1.05rem;
    line-height: 1.6;
    margin-bottom: 1.4rem;
}

.anniversary-date {
    font-size: 0.95rem;
    opacity: 0.9;
}

.signature {
    margin-top: 1.5rem;
    font-size: 1rem;
    font-style: italic;
}

/* Floating hearts */
.heart {
    position: fixed;
    width: 18px;
    height: 18px;
    background: #ff4b7d;
    transform: rotate(-45deg);
    animation: floatUp 10s infinite ease-in;
    z-index: 0;
    opacity: 0;
}

.heart::before,
.heart::after {
    content: "";
    position: absolute;
    width: 18px;
    height: 18px;
    background: #ff4b7d;
    border-radius: 50%;
}

.heart::before {
    top: -9px;
    left: 0;
}

.heart::after {
    left: 9px;
    top: 0;
}

/* Keyframes for hearts */
@keyframes floatUp {
    0% {
        transform: translateY(0) rotate(-45deg) scale(0.6);
        opacity: 0;
    }
    10% {
        opacity: 0.9;
    }
    100% {
        transform: translateY(-120vh) rotate(-45deg) scale(1.1);
        opacity: 0;
    }
}

/* A small hint text at bottom */
.hint {
    text-align: center;
    margin-top: 0.5rem;
    font-size: 0.8rem;
    color: rgba(255,255,255,0.85);
}
</style>
"""

hearts_html = """
<!-- Floating hearts placed at different positions and delays -->
<div class="heart" style="left: 8%; animation-delay: 0s;"></div>
<div class="heart" style="left: 18%; animation-delay: 2s;"></div>
<div class="heart" style="left: 28%; animation-delay: 4s;"></div>
<div class="heart" style="left: 38%; animation-delay: 1s;"></div>
<div class="heart" style="left: 48%; animation-delay: 3s;"></div>
<div class="heart" style="left: 58%; animation-delay: 5s;"></div>
<div class="heart" style="left: 68%; animation-delay: 1.5s;"></div>
<div class="heart" style="left: 78%; animation-delay: 3.5s;"></div>
<div class="heart" style="left: 88%; animation-delay: 6s;"></div>
"""

st.markdown(css, unsafe_allow_html=True)
st.markdown(hearts_html, unsafe_allow_html=True)

# ---------- MAIN CARD CONTENT ----------
today_str = date.today().strftime("%d %B %Y")

# NOTE: no leading spaces before the inner <div> lines
card_html = f"""
<div class="anniversary-card">
<div class="anniversary-title">Happy Marriage Anniversary</div>
<div class="anniversary-names">Di &amp; Jija 💑</div>

<div class="anniversary-message">
Wishing you both a lifetime full of love, laughter, and endless togetherness.<br>
May every year make your bond stronger and your smiles brighter. 💖
</div>

<div class="anniversary-date">
Best wishes on this special day  08 December 2025 
</div>

<div class="signature">
With lots of love 💝
</div>
</div>

<div class="hint">
(With lots of love From Prashant Yadav)
</div>
"""

st.markdown(card_html, unsafe_allow_html=True)
