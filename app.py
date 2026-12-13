import streamlit as st
from pathlib import Path
import base64


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="GradeLift | Make Your Study Time Count",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =========================================================
# FILE PATHS AND LOGO
# =========================================================

ROOT = Path(__file__).parent
LOGO_PATH = ROOT / "assets" / "gradelift_logo.png"


def get_logo():
    if LOGO_PATH.exists():
        with open(LOGO_PATH, "rb") as image_file:
            encoded = base64.b64encode(
                image_file.read()
            ).decode()

        return f"data:image/png;base64,{encoded}"

    return None


LOGO = get_logo()


# =========================================================
# HTML CLEANING HELPER
# =========================================================

def clean(html: str) -> str:
    """Remove indentation and blank lines from HTML."""
    return "\n".join(
        line.strip() for line in html.splitlines() if line.strip()
    )


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

/* GOOGLE FONTS */

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');


/* GLOBAL SETTINGS */

* {
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    font-family: 'DM Sans', sans-serif;
    background: #EAE7EF;
    color: #292331;
}

.stApp {
    background: #EAE7EF;
}

header[data-testid="stHeader"] {
    background: transparent;
}

footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}

.block-container {
    max-width: 1200px;
    padding-top: 25px !important;
    padding-bottom: 35px !important;
}


/* REMOVE STREAMLIT ELEMENT SPACING */

div[data-testid="stVerticalBlock"] {
    gap: 0;
}

div[data-testid="stMarkdownContainer"] {
    width: 100%;
}


/* MAIN PAGE SHELL */

.page-shell {
    max-width: 1100px;
    margin: 0 auto;
    background: #FFFFFF;
    border-radius: 38px;
    padding: 55px 55px 45px;
    overflow: hidden;
    box-shadow: 0 20px 65px rgba(43, 31, 59, 0.07);
}


/* COLOUR VARIABLES */

:root {
    --purple-dark: #30233E;
    --purple-deep: #392B49;
    --purple-main: #7650B8;
    --purple-medium: #946FDC;
    --purple-light: #E8DDF7;
    --purple-pale: #F5F0FA;
    --purple-soft: #F9F6FC;
    --text-dark: #292331;
    --text-body: #665E70;
}


/* NAVIGATION */

.topbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 80px;
    gap: 20px;
}

.brand {
    display: flex;
    align-items: center;
    gap: 13px;
    text-decoration: none;
    color: var(--text-dark);
    font-family: 'Manrope', sans-serif;
    font-size: 27px;
    font-weight: 800;
    letter-spacing: -1px;
}

.brand-logo {
    width: 42px;
    height: 42px;
    object-fit: contain;
    display: block;
}

.brand-fallback {
    width: 42px;
    height: 42px;
    border-radius: 12px;
    background: var(--purple-light);
    color: var(--purple-main);
    display: flex;
    justify-content: center;
    align-items: center;
    font-weight: 800;
    font-size: 22px;
}

.nav-right {
    display: flex;
    align-items: center;
    gap: 25px;
}

.nav-links {
    display: flex;
    align-items: center;
    gap: 24px;
}

.nav-links a {
    text-decoration: none;
    color: var(--text-body);
    font-size: 14px;
    font-weight: 600;
    transition: color 0.2s ease;
}

.nav-links a:hover {
    color: var(--purple-main);
}

.nav-actions {
    display: flex;
    align-items: center;
    gap: 10px;
}

.nav-login {
    text-decoration: none;
    color: var(--purple-dark);
    font-size: 14px;
    font-weight: 700;
    padding: 13px 19px;
}

.nav-cta {
    text-decoration: none;
    color: var(--purple-dark);
    border: 1.5px solid #C9B6E1;
    padding: 13px 21px;
    border-radius: 16px;
    font-size: 14px;
    font-weight: 700;
    transition: all 0.2s ease;
}

.nav-cta:hover {
    background: var(--purple-light);
    border-color: var(--purple-medium);
}


/* GENERAL BUTTONS */

.primary-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background: var(--purple-dark);
    color: #FFFFFF !important;
    text-decoration: none !important;
    padding: 17px 25px;
    border-radius: 17px;
    font-size: 16px;
    font-weight: 700;
    transition: all 0.2s ease;
}

.primary-button:hover {
    background: var(--purple-main);
    transform: translateY(-2px);
}

.secondary-button {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background: var(--purple-light);
    color: var(--purple-dark) !important;
    text-decoration: none !important;
    padding: 17px 25px;
    border-radius: 17px;
    font-size: 16px;
    font-weight: 700;
    transition: all 0.2s ease;
}

.secondary-button:hover {
    background: #D6C2F1;
}


/* HERO SECTION */

.hero {
    display: grid;
    grid-template-columns: 1.05fr 0.95fr;
    align-items: center;
    gap: 35px;
    margin-bottom: 100px;
}

.hero-label {
    display: inline-block;
    background: var(--purple-light);
    color: #65429F;
    padding: 13px 20px;
    border-radius: 12px;
    font-size: 14px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 27px;
}

.hero h1 {
    font-family: 'Manrope', sans-serif;
    font-size: clamp(42px, 5vw, 65px);
    line-height: 1.12;
    letter-spacing: -3px;
    font-weight: 800;
    color: var(--text-dark);
    margin: 0 0 25px;
}

.hero h1 span {
    color: var(--purple-main);
}

.hero-description {
    font-size: 19px;
    line-height: 1.85;
    color: var(--text-body);
    max-width: 570px;
    margin-bottom: 30px;
}

.hero-illustration {
    display: flex;
    justify-content: center;
    align-items: center;
    position: relative;
    padding: 15px;
}

.hero-illustration svg {
    width: 100%;
    max-width: 480px;
    height: auto;
    display: block;
}


/* SMALL BENEFITS STRIP */

.benefits-strip {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 15px;
    padding: 25px 0;
    border-top: 1px solid #EAE4F0;
    border-bottom: 1px solid #EAE4F0;
    margin-bottom: 95px;
}

.benefit {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
    color: var(--text-body);
    font-size: 15px;
    font-weight: 600;
}

.benefit-icon {
    color: var(--purple-main);
    font-size: 21px;
}


/* SECTION HEADINGS */

.section-heading {
    margin-bottom: 40px;
}

.section-heading h2 {
    font-family: 'Manrope', sans-serif;
    font-size: clamp(32px, 4vw, 45px);
    font-weight: 800;
    line-height: 1.25;
    letter-spacing: -1.8px;
    color: var(--text-dark);
    margin: 0 0 17px;
}

.highlight {
    color: #67469F;
    background: var(--purple-light);
    padding: 3px 9px;
    border-radius: 5px;
}

.section-heading p {
    font-size: 17px;
    line-height: 1.8;
    color: var(--text-body);
    max-width: 750px;
}


/* FEATURES SECTION */

.features-section {
    margin-bottom: 100px;
    scroll-margin-top: 35px;
}

.features-grid {
    display: grid;
    grid-template-columns: 1fr;
    gap: 24px;
}

.feature-card {
    display: grid;
    grid-template-columns: 1fr 130px;
    align-items: center;
    gap: 20px;
    padding: 40px;
    border-radius: 35px;
    border: 2px solid var(--purple-dark);
    box-shadow: 0 8px 0 #DCCDEB;
    min-height: 250px;
    transition: transform 0.2s ease;
}

.feature-card:hover {
    transform: translateY(-4px);
}

.feature-card.light {
    background: #FFFFFF;
    color: var(--text-dark);
}

.feature-card.dark {
    background: var(--purple-dark);
    color: #FFFFFF;
    border-color: var(--purple-dark);
    box-shadow: 0 8px 0 #CBB6E4;
}

.feature-number {
    font-size: 16px;
    font-weight: 800;
    letter-spacing: 2px;
    color: var(--purple-main);
    margin-bottom: 35px;
}

.feature-card.dark .feature-number {
    color: #B99AEF;
}

.feature-card h3 {
    font-family: 'Manrope', sans-serif;
    font-size: 29px;
    font-weight: 700;
    letter-spacing: -1px;
    margin: 0 0 20px;
    line-height: 1.3;
}

.feature-card p {
    font-size: 17px;
    line-height: 1.8;
    color: var(--text-body);
    margin: 0;
    max-width: 600px;
}

.feature-card.dark p {
    color: #D9D0E2;
}

.feature-icon {
    width: 115px;
    height: 115px;
    border-radius: 32px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: var(--purple-light);
    color: #65429F;
    font-size: 43px;
}

.feature-card.dark .feature-icon {
    background: #514163;
    color: #E6D9FF;
}


/* CALMER STUDY BANNER */

.calm-banner {
    display: grid;
    grid-template-columns: 1fr 190px;
    align-items: center;
    gap: 30px;
    background: var(--purple-pale);
    border-radius: 38px;
    padding: 55px;
    margin-bottom: 110px;
}

.calm-banner h2 {
    font-family: 'Manrope', sans-serif;
    font-size: 38px;
    line-height: 1.25;
    letter-spacing: -1.5px;
    color: var(--text-dark);
    margin: 0 0 20px;
}

.calm-banner p {
    font-size: 17px;
    line-height: 1.9;
    color: var(--text-body);
    margin-bottom: 25px;
}

.calm-illustration {
    text-align: center;
    font-size: 95px;
    color: var(--purple-medium);
}


/* HOW IT WORKS */

.steps-section {
    margin-bottom: 110px;
    scroll-margin-top: 35px;
}

.steps-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 22px;
    margin-top: 40px;
}

.step-card {
    background: var(--purple-soft);
    border: 1.5px solid #E8DDF4;
    border-radius: 30px;
    padding: 35px;
    min-height: 260px;
}

.step-number {
    font-family: 'Manrope', sans-serif;
    font-size: 43px;
    font-weight: 800;
    color: var(--purple-medium);
    margin-bottom: 35px;
}

.step-card h3 {
    font-family: 'Manrope', sans-serif;
    font-size: 22px;
    font-weight: 700;
    color: var(--text-dark);
    margin-bottom: 15px;
}

.step-card p {
    font-size: 17px;
    line-height: 1.8;
    color: var(--text-body);
    margin: 0;
}


/* WHY GRADELIFT */

.why-section {
    margin-bottom: 100px;
    scroll-margin-top: 35px;
}

.why-box {
    background: var(--purple-pale);
    border-radius: 38px;
    padding: 55px 45px;
    display: grid;
    grid-template-columns: 1fr 200px;
    align-items: center;
    gap: 30px;
}

.why-box h2 {
    font-family: 'Manrope', sans-serif;
    font-size: 39px;
    line-height: 1.3;
    letter-spacing: -1.5px;
    color: var(--text-dark);
    margin: 0 0 25px;
}

.why-box p {
    font-size: 18px;
    line-height: 1.9;
    color: var(--text-body);
    margin-bottom: 28px;
}

.why-symbol {
    font-size: 100px;
    color: var(--purple-medium);
    text-align: center;
}


/* FINAL CTA */

.final-cta {
    background: var(--purple-dark);
    border-radius: 38px;
    padding: 65px 55px;
    margin-bottom: 75px;
    color: #FFFFFF;
}

.final-cta h2 {
    font-family: 'Manrope', sans-serif;
    font-size: 43px;
    line-height: 1.3;
    letter-spacing: -1.5px;
    color: #FFFFFF;
    margin: 0 0 25px;
    max-width: 650px;
}

.final-cta p {
    font-size: 18px;
    line-height: 1.8;
    color: #D7CDDF;
    margin-bottom: 30px;
    max-width: 700px;
}


/* FOOTER */

.site-footer {
    border-top: 1px solid #EAE4F0;
    padding-top: 30px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
}

.footer-brand {
    font-family: 'Manrope', sans-serif;
    font-weight: 800;
    font-size: 21px;
    color: var(--text-dark);
}

.footer-text {
    color: var(--text-body);
    font-size: 14px;
    line-height: 1.7;
}

.footer-links {
    display: flex;
    gap: 20px;
}

.footer-links a {
    color: var(--purple-main);
    text-decoration: none;
    font-weight: 700;
    font-size: 14px;
}


/* SIGNUP AND LOGIN MODALS */

.modal {
    display: none;
    position: fixed;
    z-index: 99999;
    inset: 0;
    width: 100%;
    height: 100%;
    background: rgba(30, 22, 39, 0.65);
    align-items: center;
    justify-content: center;
    padding: 20px;
}

.modal:target {
    display: flex;
}

.modal-content {
    position: relative;
    background: #FFFFFF;
    width: 100%;
    max-width: 460px;
    padding: 45px 35px;
    border-radius: 30px;
    text-align: center;
    box-shadow: 0 20px 80px rgba(0,0,0,0.2);
}

.modal-icon {
    width: 70px;
    height: 70px;
    margin: 0 auto 22px;
    background: var(--purple-light);
    border-radius: 22px;
    display: flex;
    justify-content: center;
    align-items: center;
    font-size: 30px;
    color: var(--purple-main);
}

.modal-content h2 {
    font-family: 'Manrope', sans-serif;
    font-size: 27px;
    font-weight: 800;
    color: var(--text-dark);
    margin-bottom: 15px;
}

.modal-content p {
    color: var(--text-body);
    font-size: 16px;
    line-height: 1.8;
    margin-bottom: 25px;
}

.modal-close {
    display: inline-block;
    text-decoration: none;
    color: var(--purple-main);
    font-weight: 700;
    padding: 12px 20px;
    border: 1px solid #D9C9EC;
    border-radius: 12px;
}


/* MOBILE RESPONSIVENESS */

@media screen and (max-width: 850px) {

    .block-container {
        padding: 15px 10px 25px !important;
    }

    .page-shell {
        padding: 35px 28px;
        border-radius: 30px;
    }

    .topbar {
        margin-bottom: 65px;
    }

    .nav-links {
        display: none;
    }

    .nav-right {
        gap: 10px;
    }

    .brand {
        font-size: 23px;
    }

    .brand-logo {
        width: 39px;
        height: 39px;
    }

    .hero {
        grid-template-columns: 1fr;
        gap: 20px;
        margin-bottom: 65px;
    }

    .hero h1 {
        font-size: 48px;
        letter-spacing: -2px;
    }

    .hero-description {
        font-size: 18px;
    }

    .hero-illustration {
        padding: 5px;
        margin-top: 5px;
    }

    .hero-illustration svg {
        max-width: 390px;
    }

    .benefits-strip {
        margin-bottom: 70px;
    }

    .feature-card {
        padding: 30px;
        grid-template-columns: 1fr 95px;
        min-height: 225px;
        border-radius: 28px;
    }

    .feature-card h3 {
        font-size: 25px;
    }

    .feature-card p {
        font-size: 16px;
    }

    .feature-icon {
        width: 85px;
        height: 85px;
        font-size: 34px;
        border-radius: 25px;
    }

    .calm-banner {
        padding: 35px;
        grid-template-columns: 1fr 100px;
        margin-bottom: 75px;
    }

    .calm-banner h2 {
        font-size: 31px;
    }

    .steps-grid {
        gap: 15px;
    }

    .step-card {
        padding: 25px;
    }

    .step-card h3 {
        font-size: 19px;
    }

    .why-box {
        padding: 40px 30px;
        grid-template-columns: 1fr 100px;
    }

    .why-box h2 {
        font-size: 32px;
    }

    .final-cta {
        padding: 45px 35px;
    }

    .final-cta h2 {
        font-size: 35px;
    }

}


@media screen and (max-width: 550px) {

    .page-shell {
        padding: 28px 22px 35px;
        border-radius: 25px;
    }

    .topbar {
        margin-bottom: 55px;
    }

    .brand {
        font-size: 20px;
        gap: 9px;
    }

    .brand-logo {
        width: 36px;
        height: 36px;
    }

    .brand-fallback {
        width: 36px;
        height: 36px;
    }

    .nav-login {
        font-size: 13px;
        padding: 10px 8px;
    }

    .nav-cta {
        font-size: 12px;
        padding: 12px 13px;
        border-radius: 12px;
    }

    .hero-label {
        font-size: 11px;
        letter-spacing: 1.3px;
        padding: 12px 14px;
    }

    .hero h1 {
        font-size: 43px;
        line-height: 1.15;
    }

    .hero-description {
        font-size: 17px;
        line-height: 1.8;
    }

    .benefits-strip {
        grid-template-columns: 1fr;
        gap: 20px;
        padding: 25px 0;
    }

    .benefit {
        justify-content: flex-start;
        font-size: 15px;
    }

    .section-heading h2 {
        font-size: 33px;
    }

    .section-heading p {
        font-size: 16px;
    }

    .feature-card {
        grid-template-columns: 1fr;
        padding: 28px 25px;
        min-height: auto;
        gap: 20px;
    }

    .feature-number {
        margin-bottom: 23px;
        font-size: 14px;
    }

    .feature-card h3 {
        font-size: 25px;
        margin-bottom: 15px;
    }

    .feature-card p {
        font-size: 16px;
        line-height: 1.8;
    }

    .feature-icon {
        width: 70px;
        height: 70px;
        font-size: 29px;
        border-radius: 20px;
        grid-row: 1;
        justify-self: end;
        margin-bottom: -10px;
    }

    .calm-banner {
        grid-template-columns: 1fr;
        padding: 32px 25px;
        margin-bottom: 75px;
    }

    .calm-banner h2 {
        font-size: 32px;
    }

    .calm-banner p {
        font-size: 16px;
    }

    .calm-illustration {
        font-size: 65px;
    }

    .steps-grid {
        grid-template-columns: 1fr;
        gap: 16px;
    }

    .step-card {
        min-height: 215px;
        padding: 27px;
    }

    .step-number {
        font-size: 38px;
        margin-bottom: 25px;
    }

    .step-card h3 {
        font-size: 21px;
    }

    .step-card p {
        font-size: 16px;
    }

    .why-box {
        grid-template-columns: 1fr;
        padding: 35px 25px;
    }

    .why-box h2 {
        font-size: 32px;
    }

    .why-box p {
        font-size: 16px;
    }

    .why-symbol {
        font-size: 65px;
    }

    .final-cta {
        padding: 38px 27px;
        border-radius: 28px;
    }

    .final-cta h2 {
        font-size: 32px;
    }

    .final-cta p {
        font-size: 16px;
    }

    .site-footer {
        flex-direction: column;
        align-items: flex-start;
        gap: 15px;
    }

    .footer-links {
        flex-wrap: wrap;
    }

    .modal-content {
        padding: 35px 25px;
    }

}

</style>
""", unsafe_allow_html=True)


# =========================================================
# LOGO HTML
# =========================================================

if LOGO:
    logo_html = f'<img src="{LOGO}" class="brand-logo" alt="GradeLift logo">'
else:
    logo_html = '<div class="brand-fallback">G</div>'


# =========================================================
# LANDING PAGE HTML
# =========================================================

page_html = f"""

<main class="page-shell" id="top">

<!-- NAVIGATION -->

<header class="topbar">

    <a class="brand" href="#top">
        {logo_html}
        <span>GradeLift</span>
    </a>

    <div class="nav-right">

        <nav class="nav-links">
            <a href="#features">Features</a>
            <a href="#how-it-works">How it works</a>
            <a href="#why-gradelift">Our approach</a>
        </nav>

        <div class="nav-actions">
            <a href="#login-modal" class="nav-login">
                Login
            </a>

            <a href="#signup-modal" class="nav-cta">
                Get started ↗
            </a>
        </div>

    </div>

</header>


<!-- HERO SECTION -->

<section class="hero">

    <div class="hero-content">

        <div class="hero-label">
            A BETTER WAY TO ORGANISE YOUR LEARNING
        </div>

        <h1>
            Make your study
            <span>time count.</span>
        </h1>

        <p class="hero-description">
            Your courses, study materials and daily plans —
            brought together in one thoughtful space.
            Build a study routine that fits your workload
            and your life.
        </p>

        <a href="#signup-modal" class="primary-button">
            Get started →
        </a>

    </div>


    <!-- HERO ILLUSTRATION -->

    <div class="hero-illustration">

        <svg viewBox="0 0 500 440"
             xmlns="http://www.w3.org/2000/svg">

            <circle cx="250" cy="220" r="170"
                    fill="#F5F0FA"/>

            <ellipse cx="250" cy="220"
                     rx="215" ry="75"
                     fill="none"
                     stroke="#C6B0E9"
                     stroke-width="3"
                     transform="rotate(-25 250 220)"/>

            <ellipse cx="250" cy="220"
                     rx="215" ry="75"
                     fill="none"
                     stroke="#DED2F0"
                     stroke-width="3"
                     transform="rotate(25 250 220)"/>

            <circle cx="55" cy="120" r="11"
                    fill="#9C79DE"/>

            <circle cx="445" cy="310" r="9"
                    fill="#9C79DE"/>

            <path d="M250 115 L370 170 L345 310
                     L155 310 L130 170 Z"
                  fill="#E1D2F4"
                  opacity="0.6"/>

            <g transform="rotate(-10 250 220)">

                <rect x="120" y="135"
                      width="260" height="190"
                      rx="38"
                      fill="#D6C4ED"/>

                <rect x="105" y="120"
                      width="260" height="190"
                      rx="38"
                      fill="#B89AE9"
                      stroke="#30233E"
                      stroke-width="5"/>

                <rect x="130" y="120"
                      width="25" height="190"
                      fill="#946FDC"/>

                <line x1="155" y1="120"
                      x2="155" y2="310"
                      stroke="#7650B8"
                      stroke-width="3"/>

                <text x="240" y="225"
                      font-family="Manrope, sans-serif"
                      font-size="45"
                      font-weight="800"
                      fill="white">
                    GL
                </text>

            </g>


            <!-- TOP LABEL -->

            <rect x="265" y="80"
                  width="160" height="65"
                  rx="18"
                  fill="#DCCCED"/>

            <rect x="255" y="70"
                  width="160" height="65"
                  rx="18"
                  fill="white"
                  stroke="#30233E"
                  stroke-width="4"/>

            <text x="335" y="110"
                  text-anchor="middle"
                  font-family="DM Sans"
                  font-size="16"
                  font-weight="800"
                  fill="#59436F">
                YOUR PLAN ✓
            </text>


            <!-- BOTTOM LABEL -->

            <g transform="rotate(-15 180 340)">

                <rect x="80" y="310"
                      width="200" height="65"
                      rx="20"
                      fill="#DCCCED"/>

                <rect x="70" y="300"
                      width="200" height="65"
                      rx="20"
                      fill="white"
                      stroke="#30233E"
                      stroke-width="4"/>

                <text x="170" y="340"
                      text-anchor="middle"
                      font-family="DM Sans"
                      font-size="15"
                      font-weight="800"
                      fill="#59436F">
                    ONE STEP AT A TIME
                </text>

            </g>


            <!-- DECORATIVE STAR -->

            <path d="M435 200 L446 220 L466 230
                     L446 240 L435 260
                     L424 240 L404 230
                     L424 220 Z"
                  fill="#946FDC"/>

            <path d="M60 310 L67 323 L80 330
                     L67 337 L60 350
                     L53 337 L40 330
                     L53 323 Z"
                  fill="none"
                  stroke="#946FDC"
                  stroke-width="3"/>

        </svg>

    </div>

</section>


<!-- BENEFITS STRIP -->

<div class="benefits-strip">

    <div class="benefit">
        <span class="benefit-icon">✦</span>
        Organise your courses
    </div>

    <div class="benefit">
        <span class="benefit-icon">◷</span>
        Plan your study time
    </div>

    <div class="benefit">
        <span class="benefit-icon">↗</span>
        Track your progress
    </div>

</div>


<!-- FEATURES SECTION -->

<section class="features-section" id="features">

    <div class="section-heading">

        <h2>
            <span class="highlight">Everything</span>
            has its place.
        </h2>

        <p>
            GradeLift brings the different parts of your academic
            life together, helping you organise your workload,
            plan your study time and keep track of your progress.
        </p>

    </div>


    <div class="features-grid">


        <!-- FEATURE 1 -->

        <article class="feature-card light">

            <div>

                <div class="feature-number">
                    01 / ORGANISE
                </div>

                <h3>Course organisation</h3>

                <p>
                    Keep courses and topics organised, and add
                    new ones as your semester moves forward.
                </p>

            </div>

            <div class="feature-icon">
                ▤
            </div>

        </article>


        <!-- FEATURE 2 -->

        <article class="feature-card dark">

            <div>

                <div class="feature-number">
                    02 / ADD YOUR MATERIALS
                </div>

                <h3>Material-aware planning</h3>

                <p>
                    Record pages, slides, videos and questions
                    so your workload is more than just a list
                    of topics.
                </p>

            </div>

            <div class="feature-icon">
                ✎
            </div>

        </article>


        <!-- FEATURE 3 -->

        <article class="feature-card light">

            <div>

                <div class="feature-number">
                    03 / MAKE A PLAN
                </div>

                <h3>Realistic daily plans</h3>

                <p>
                    Plan around your available time, personal
                    study pace, priorities and commitments.
                </p>

            </div>

            <div class="feature-icon">
                ◷
            </div>

        </article>


        <!-- FEATURE 4 -->

        <article class="feature-card dark">

            <div>

                <div class="feature-number">
                    04 / SEE YOUR GROWTH
                </div>

                <h3>Progress you can see</h3>

                <p>
                    Track completed work, identify topics
                    that need attention and reflect on
                    your consistency.
                </p>

            </div>

            <div class="feature-icon">
                ↗
            </div>

        </article>


        <!-- FEATURE 5 -->

        <article class="feature-card light">

            <div>

                <div class="feature-number">
                    05 / STAY FLEXIBLE
                </div>

                <h3>Flexible rescheduling</h3>

                <p>
                    Move unfinished tasks and adjust your
                    day when lectures or life get in the way.
                </p>

            </div>

            <div class="feature-icon">
                ↻
            </div>

        </article>


        <!-- FEATURE 6 -->

        <article class="feature-card dark">

            <div>

                <div class="feature-number">
                    06 / FIND YOUR BALANCE
                </div>

                <h3>Rest built in</h3>

                <p>
                    Make space for breaks and personal time
                    instead of treating rest as an afterthought.
                </p>

            </div>

            <div class="feature-icon">
                ☾
            </div>

        </article>


    </div>

</section>


<!-- CALMER STUDY SECTION -->

<section class="calm-banner">

    <div>

        <h2>
            A calmer way<br>
            to study.
        </h2>

        <p>
            GradeLift is built on a simple idea: a good
            study plan should help you learn consistently
            without asking you to fill every hour of your day.
            Your plan should support your life, not take it over.
        </p>

        <a href="#signup-modal" class="primary-button">
            Build your study routine →
        </a>

    </div>

    <div class="calm-illustration">
        ◎
    </div>

</section>


<!-- HOW IT WORKS -->

<section class="steps-section" id="how-it-works">

    <div class="section-heading">

        <h2>
            Your study journey,
            <span class="highlight">
                one step at a time.
            </span>
        </h2>

        <p>
            A simple flow to help you move from a busy
            course list to a study plan you can actually follow.
        </p>

    </div>


    <div class="steps-grid">


        <article class="step-card">

            <div class="step-number">01</div>

            <h3>Bring in your courses</h3>

            <p>
                Add the courses and topics you're
                working through.
            </p>

        </article>


        <article class="step-card">

            <div class="step-number">02</div>

            <h3>Map your materials</h3>

            <p>
                Enter pages, slides, videos or
                question counts.
            </p>

        </article>


        <article class="step-card">

            <div class="step-number">03</div>

            <h3>Shape your day</h3>

            <p>
                Generate a plan that respects your
                time and study pace.
            </p>

        </article>


        <article class="step-card">

            <div class="step-number">04</div>

            <h3>Keep moving forward</h3>

            <p>
                Track progress and adjust as your
                schedule changes.
            </p>

        </article>


    </div>

</section>


<!-- WHY GRADELIFT -->

<section class="why-section" id="why-gradelift">

    <div class="why-box">

        <div>

            <h2>
                Progress needs<br>
                breathing room.
            </h2>

            <p>
                GradeLift is built on a simple idea:
                a good study plan should help you learn
                consistently without asking you to fill
                every hour of your day.

                Make room for rest, stay aware of your
                progress and build a routine that works
                with your life.
            </p>

            <a href="#signup-modal" class="primary-button">
                Get started →
            </a>

        </div>

        <div class="why-symbol">
            ✓
        </div>

    </div>

</section>


<!-- FINAL CALL TO ACTION -->

<section class="final-cta">

    <h2>
        Plan with purpose.<br>
        Learn at your pace.
    </h2>

    <p>
        Make room for rest, stay aware of your progress
        and take your next step with confidence.
    </p>

    <a href="#signup-modal" class="secondary-button">
        Get started →
    </a>

</section>


<!-- FOOTER -->

<footer class="site-footer">

    <div>

        <div class="footer-brand">
            GradeLift
        </div>

        <div class="footer-text">
            © 2026 GradeLift. All rights reserved.
        </div>

    </div>


    <div class="footer-links">

        <a href="#top">Back to top ↑</a>

        <a href="#login-modal">Login</a>

        <a href="#signup-modal">Sign up</a>

    </div>

</footer>


<!-- SIGN-UP MODAL -->

<div class="modal" id="signup-modal">

    <div class="modal-content">

        <div class="modal-icon">
            ✦
        </div>

        <h2>Something good is coming!</h2>

        <p>
            We're working on making GradeLift available
            to you. Sign-up isn't available just yet,
            but we're getting things ready.
        </p>

        <a href="#top" class="modal-close">
            Back to GradeLift
        </a>

    </div>

</div>


<!-- LOGIN MODAL -->

<div class="modal" id="login-modal">

    <div class="modal-content">

        <div class="modal-icon">
            ♡
        </div>

        <h2>Login isn't available yet.</h2>

        <p>
            We're still working on the GradeLift
            login experience. You'll be able to access
            your study space once it's ready.
        </p>

        <a href="#top" class="modal-close">
            Back to GradeLift
        </a>

    </div>

</div>


</main>

"""


# =========================================================
# RENDER PAGE
# =========================================================

st.markdown(clean(page_html), unsafe_allow_html=True)
