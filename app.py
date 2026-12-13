import streamlit as st
from pathlib import Path
import base64
import textwrap

# ==========================================
# GRADELIFT LANDING PAGE
# ==========================================

st.set_page_config(
    page_title="GradeLift | Make Your Study Time Count",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# LOGO
# ==========================================

LOGO_PATH = Path("assets/gradelift_logo.png")


def get_logo():

    if LOGO_PATH.exists():

        encoded = base64.b64encode(
            LOGO_PATH.read_bytes()
        ).decode()

        return f"""
        <img
            src="data:image/png;base64,{encoded}"
            class="brand-logo"
            alt="GradeLift"
        >
        """

    return """
    <div class="brand-mark">G</div>
    """


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown(textwrap.dedent(f"""
<style>

@import url(
'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap'
);

:root {

    --ink: #24202D;

    --muted: #777180;

    --purple: #9B7BE8;

    --purple-dark: #302443;

    --purple-mid: #C5B1F5;

    --purple-soft: #EEE8FB;

    --purple-pale: #F7F4FC;

    --white: #FFFFFF;

}

/* GENERAL */

html, body, [class*="css"] {

    font-family: 'DM Sans', sans-serif;

    color: var(--ink);

}

.stApp {

    background: #E9E6ED;

}

[data-testid="stHeader"],
[data-testid="stToolbar"],
#MainMenu,
footer {

    visibility: hidden;

    height: 0;

}

.block-container {

    max-width: 1040px;

    padding: 0 0 2.5rem 0 !important;

}

/* MAIN PAGE CONTAINER */

.page-shell {

    background: var(--white);

    border-radius: 30px;

    margin: 28px auto 38px auto;

    padding: 30px clamp(22px, 5.5vw, 64px) 24px;

    box-shadow: 0 18px 55px rgba(43, 32, 60, 0.08);

    overflow: hidden;

}

/* NAVIGATION */

.topbar {

    display: flex;

    align-items: center;

    justify-content: space-between;

    gap: 18px;

    padding-bottom: 45px;

}

.brand {

    display: flex;

    align-items: center;

    gap: 8px;

    text-decoration: none;

    color: var(--ink);

    font-weight: 800;

    font-size: 14px;

    letter-spacing: -.4px;

    white-space: nowrap;

}

/* SMALL LOGO */

.brand-logo {

    width: 25px;

    height: 25px;

    object-fit: contain;

    display: inline-block;

}

.brand-mark {

    width: 24px;

    height: 24px;

    border-radius: 8px;

    display: flex;

    align-items: center;

    justify-content: center;

    background: var(--purple);

    color: white;

    font-size: 13px;

    font-weight: 800;

}

.nav-links {

    display: flex;

    align-items: center;

    gap: clamp(12px, 2.2vw, 27px);

    font-size: 11px;

    font-weight: 600;

}

.nav-links a {

    color: #554F5E;

    text-decoration: none;

}

.nav-links a:hover {

    color: var(--purple);

}

.nav-cta {

    border: 1px solid #D8D0E4;

    border-radius: 9px;

    padding: 9px 13px;

    color: var(--ink) !important;

}

/* HERO SECTION */

.hero {

    display: grid;

    grid-template-columns: 1.05fr .95fr;

    align-items: center;

    gap: 24px;

    padding-bottom: 38px;

}

.eyebrow {

    display: inline-block;

    color: #7054B5;

    background: var(--purple-soft);

    padding: 6px 10px;

    border-radius: 6px;

    text-transform: uppercase;

    letter-spacing: 1.2px;

    font-size: 9px;

    font-weight: 800;

    margin-bottom: 15px;

}

h1 {

    font-family: 'Manrope', sans-serif;

    font-size: clamp(34px, 4.3vw, 51px);

    line-height: 1.12;

    letter-spacing: -2.1px;

    margin: 0 0 15px;

    color: var(--ink);

    max-width: 490px;

}

.hero-copy {

    max-width: 410px;

    color: var(--muted);

    font-size: 13px;

    line-height: 1.8;

    margin-bottom: 22px;

}

/* BUTTONS */

.primary-link {

    display: inline-flex;

    align-items: center;

    gap: 10px;

    background: var(--purple-dark);

    color: white !important;

    padding: 12px 17px;

    border-radius: 9px;

    text-decoration: none;

    font-size: 11px;

    font-weight: 700;

    transition: .2s;

}

.primary-link:hover {

    background: #493664;

    transform: translateY(-2px);

}

/* HERO ILLUSTRATION */

.hero-art {

    min-height: 270px;

    position: relative;

    display: flex;

    align-items: center;

    justify-content: center;

    background:

    radial-gradient(
        circle at 50% 50%,
        #F0EAFB 0 27%,
        transparent 28%
    ),

    radial-gradient(
        circle at 52% 50%,
        #FAF8FD 0 52%,
        transparent 53%
    );

}

.orbit {

    position: absolute;

    width: 85%;

    height: 45%;

    border: 1.5px solid #C7B7E7;

    border-radius: 50%;

    transform: rotate(-23deg);

}

.orbit.two {

    width: 95%;

    height: 28%;

    transform: rotate(24deg);

    border-color: #DDD4ED;

}

.study-stack {

    position: relative;

    z-index: 2;

    width: 185px;

    height: 165px;

    transform: rotate(-8deg);

}

.book {

    position: absolute;

    width: 145px;

    height: 91px;

    left: 19px;

    top: 39px;

    border-radius: 12px 18px 18px 12px;

    background: #B79BEF;

    border: 2px solid #2E2638;

    box-shadow: 7px 8px 0 #DDD4ED;

    transform: skewY(-8deg);

}

.book:before {

    content: "";

    position: absolute;

    left: 13px;

    top: 0;

    bottom: 0;

    width: 8px;

    background: #8F70D2;

    border-right: 1px solid #594578;

}

.book:after {

    content: "GL";

    position: absolute;

    right: 17px;

    top: 24px;

    color: white;

    font-size: 28px;

    font-weight: 800;

}

.note-card {

    position: absolute;

    z-index: 3;

    background: white;

    border: 1.5px solid #2E2638;

    border-radius: 9px;

    padding: 9px 11px;

    box-shadow: 3px 4px 0 #D8CDEC;

    font-size: 9px;

    font-weight: 800;

    color: #514267;

}

.note-card.one {

    top: 9px;

    right: 2px;

    transform: rotate(7deg);

}

.note-card.two {

    bottom: 5px;

    left: 0;

    transform: rotate(-8deg);

}

.spark {

    position: absolute;

    width: 13px;

    height: 13px;

    border-radius: 50%;

    background: #A88BE9;

}

.spark.a {

    top: 27px;

    left: 13%;

}

.spark.b {

    bottom: 30px;

    right: 13%;

    width: 8px;

    height: 8px;

}

.art-star {

    position: absolute;

    color: #8E6ED0;

    font-size: 28px;

}

.art-star.a {

    right: 7%;

    top: 44%;

}

.art-star.b {

    left: 8%;

    bottom: 18%;

    font-size: 20px;

}

/* BENEFITS STRIP */

.value-strip {

    display: grid;

    grid-template-columns: repeat(4, 1fr);

    gap: 10px;

    padding: 19px 0 43px;

    border-top: 1px solid #F1EDF5;

    border-bottom: 1px solid #F1EDF5;

}

.value-item {

    text-align: center;

    color: #5F566B;

    font-size: 11px;

    font-weight: 700;

}

.value-item span {

    display: block;

    color: #A18BC9;

    font-size: 20px;

    margin-bottom: 5px;

}

/* SECTION HEADINGS */

.section-heading {

    display: flex;

    align-items: center;

    gap: 15px;

    margin: 42px 0 20px;

}

.section-heading h2 {

    font-family: 'Manrope', sans-serif;

    font-size: 22px;

    letter-spacing: -.8px;

    margin: 0;

}

.section-heading p {

    color: var(--muted);

    font-size: 10px;

    line-height: 1.6;

    max-width: 390px;

    margin: 0;

}

.highlight {

    background: #E5DAF9;

    padding: 2px 6px 4px;

}

/* FEATURE CARDS */

.feature-grid {

    display: grid;

    grid-template-columns: repeat(2, minmax(0, 1fr));

    gap: 17px;

}

.feature-card {

    min-height: 150px;

    border: 1.5px solid #30283A;

    border-radius: 19px;

    padding: 20px;

    display: flex;

    align-items: center;

    justify-content: space-between;

    gap: 12px;

    box-shadow: 0 4px 0 #E5DEED;

    background: white;

}

.feature-card.dark {

    background: #30283A;

    color: white;

    border-color: #30283A;

    box-shadow: 0 4px 0 #CFC3E2;

}

.feature-text {

    max-width: 230px;

}

.feature-number {

    color: #9B7BE8;

    font-size: 10px;

    font-weight: 800;

    letter-spacing: 1px;

    margin-bottom: 10px;

}

.feature-card h3 {

    font-family: 'Manrope', sans-serif;

    font-size: 17px;

    line-height: 1.2;

    margin: 0 0 8px;

}

.feature-card p {

    color: #81798A;

    font-size: 10px;

    line-height: 1.65;

    margin: 0;

}

.feature-card.dark p {

    color: #D0C9D8;

}

.feature-icon {

    flex: 0 0 68px;

    width: 68px;

    height: 68px;

    border-radius: 18px;

    display: flex;

    align-items: center;

    justify-content: center;

    background: var(--purple-soft);

    color: #7658B8;

    font-size: 29px;

}

.feature-card.dark .feature-icon {

    background: #514264;

    color: #E6DCFB;

}

/* CALMER STUDY SECTION */

.journey-banner {

    margin: 48px 0 42px;

    padding: 27px 32px;

    border-radius: 20px;

    background: #F4F0FA;

    display: flex;

    align-items: center;

    justify-content: space-between;

    gap: 20px;

    overflow: hidden;

}

.journey-banner h2 {

    font-family: 'Manrope', sans-serif;

    font-size: 22px;

    margin: 0 0 8px;

}

.journey-banner p {

    color: var(--muted);

    font-size: 11px;

    line-height: 1.7;

    max-width: 440px;

    margin: 0 0 15px;

}

.banner-art {

    min-width: 150px;

    height: 105px;

    position: relative;

    display: flex;

    align-items: center;

    justify-content: center;

}

.banner-orbit {

    position: absolute;

    width: 145px;

    height: 53px;

    border: 1.5px solid #B7A5D6;

    border-radius: 50%;

    transform: rotate(-12deg);

}

.banner-orbit.second {

    transform: rotate(18deg);

    width: 125px;

}

.banner-dot {

    z-index: 2;

    width: 52px;

    height: 52px;

    border-radius: 18px;

    background: #9D7BDD;

    color: white;

    display: flex;

    align-items: center;

    justify-content: center;

    font-size: 25px;

}

/* HOW IT WORKS */

.steps {

    display: grid;

    grid-template-columns: repeat(4, 1fr);

    gap: 13px;

    margin: 24px 0 43px;

}

.step {

    padding: 17px 14px;

    border-radius: 14px;

    background: #FAF8FD;

    border: 1px solid #EEE8F6;

}

.step-no {

    color: #9A7BD5;

    font-size: 23px;

    font-weight: 800;

    margin-bottom: 12px;

}

.step h3 {

    font-size: 12px;

    margin: 0 0 7px;

}

.step p {

    font-size: 10px;

    line-height: 1.6;

    color: var(--muted);

    margin: 0;

}

/* FINAL CTA */

.closing {

    background: #30283A;

    color: white;

    border-radius: 20px;

    padding: 28px 30px;

    display: flex;

    align-items: center;

    justify-content: space-between;

    gap: 20px;

    margin: 38px 0 24px;

}

.closing h2 {

    font-family: 'Manrope', sans-serif;

    font-size: 22px;

    line-height: 1.25;

    margin: 0 0 8px;

}

.closing p {

    color: #D5CDDD;

    font-size: 10px;

    margin: 0;

    line-height: 1.6;

}

.closing .primary-link {

    background: #C5AFF2;

    color: #2C2339 !important;

    white-space: nowrap;

}

/* FOOTER */

.footer {

    display: flex;

    align-items: center;

    justify-content: space-between;

    gap: 15px;

    padding: 13px 0 2px;

    color: #91899A;

    font-size: 9px;

}

.footer-links {

    display: flex;

    gap: 17px;

}

.footer a {

    color: #716A79;

    text-decoration: none;

}

/* MOBILE RESPONSIVENESS */

@media (max-width: 700px) {

    .block-container {

        padding: 0 10px !important;

    }

    .page-shell {

        margin: 10px auto 20px;

        border-radius: 22px;

        padding: 22px 19px;

    }

    .topbar {

        padding-bottom: 30px;

    }

    .nav-links {

        gap: 10px;

        font-size: 9px;

    }

    .nav-links a:not(.nav-cta) {

        display: none;

    }

    .hero {

        grid-template-columns: 1fr;

        gap: 5px;

    }

    .hero-art {

        min-height: 220px;

    }

    .value-strip {

        grid-template-columns: repeat(2, 1fr);

        row-gap: 18px;

    }

    .section-heading {

        align-items: flex-start;

        flex-direction: column;

        gap: 7px;

    }

    .feature-grid {

        grid-template-columns: 1fr;

    }

    .feature-card {

        min-height: 135px;

    }

    .journey-banner {

        padding: 23px 20px;

    }

    .banner-art {

        min-width: 105px;

        transform: scale(.8);

    }

    .steps {

        grid-template-columns: repeat(2, 1fr);

    }

    .closing {

        align-items: flex-start;

        flex-direction: column;

        padding: 25px 22px;

    }

    .footer {

        align-items: flex-start;

        flex-direction: column;

    }

}

@media (max-width: 390px) {

    .brand {

        font-size: 12px;

    }

    .nav-cta {

        padding: 8px 9px;

    }

    .journey-banner {

        gap: 0;

    }

    .banner-art {

        display: none;

    }

    .feature-icon {

        width: 55px;

        height: 55px;

        flex-basis: 55px;

        font-size: 24px;

    }

}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LANDING PAGE CONTENT
# ==========================================

st.markdown(f"""

<main class="page-shell" id="top">

    <!-- NAVIGATION -->

    <header class="topbar">

        <a class="brand" href="#top">

            {get_logo()}

            <span>GradeLift</span>

        </a>

        <nav class="nav-links">

            <a href="#features">Features</a>

            <a href="#how-it-works">How it works</a>

            <a href="#why-gradelift">Our approach</a>

            <a class="nav-cta" href="#get-started">
                Get started ↗
            </a>

        </nav>

    </header>


    <!-- HERO SECTION -->

    <section class="hero">

        <div>

            <span class="eyebrow">
                A better way to organise your learning
            </span>

            <h1>
                Make your study time count.
            </h1>

            <p class="hero-copy">

                Your courses, study materials and daily plans —
                brought together in one thoughtful space.

                Build a study routine that fits your workload
                and your life.

            </p>

            <a class="primary-link" href="#get-started">

                Get started →

            </a>

        </div>


        <!-- HERO ILLUSTRATION -->

        <div class="hero-art">

            <div class="orbit"></div>

            <div class="orbit two"></div>

            <span class="spark a"></span>

            <span class="spark b"></span>

            <span class="art-star a">✦</span>

            <span class="art-star b">✧</span>

            <div class="study-stack">

                <div class="book"></div>

                <div class="note-card one">
                    YOUR PLAN ✓
                </div>

                <div class="note-card two">
                    ONE STEP AT A TIME
                </div>

            </div>

        </div>

    </section>


    <!-- BENEFITS STRIP -->

    <section class="value-strip">

        <div class="value-item">

            <span>▤</span>

            Courses in one place

        </div>

        <div class="value-item">

            <span>✎</span>

            Materials organised

        </div>

        <div class="value-item">

            <span>◷</span>

            Plans that fit your day

        </div>

        <div class="value-item">

            <span>↗</span>

            Progress you can see

        </div>

    </section>


    <!-- FEATURES SECTION -->

    <section id="features">

        <div class="section-heading">

            <h2>
                <span class="highlight">Everything</span>
                has its place.
            </h2>

            <p>

                GradeLift brings the different parts of your
                academic life together, helping you organise
                your workload, plan your study time and keep
                track of your progress.

            </p>

        </div>


        <div class="feature-grid">


            <!-- FEATURE 1 -->

            <article class="feature-card">

                <div class="feature-text">

                    <div class="feature-number">
                        01 / ORGANISE
                    </div>

                    <h3>
                        Course organisation
                    </h3>

                    <p>

                        Keep courses and topics organised,
                        and add new ones as your semester
                        moves forward.

                    </p>

                </div>

                <div class="feature-icon">
                    ▤
                </div>

            </article>


            <!-- FEATURE 2 -->

            <article class="feature-card dark">

                <div class="feature-text">

                    <div class="feature-number">
                        02 / ADD YOUR MATERIALS
                    </div>

                    <h3>
                        Material-aware planning
                    </h3>

                    <p>

                        Record pages, slides, videos and
                        questions so your workload is more
                        than just a list of topics.

                    </p>

                </div>

                <div class="feature-icon">
                    ✎
                </div>

            </article>


            <!-- FEATURE 3 -->

            <article class="feature-card dark">

                <div class="feature-text">

                    <div class="feature-number">
                        03 / MAKE A PLAN
                    </div>

                    <h3>
                        Realistic daily plans
                    </h3>

                    <p>

                        Plan around your available time,
                        personal study pace, priorities
                        and commitments.

                    </p>

                </div>

                <div class="feature-icon">
                    ◷
                </div>

            </article>


            <!-- FEATURE 4 -->

            <article class="feature-card">

                <div class="feature-text">

                    <div class="feature-number">
                        04 / SEE YOUR GROWTH
                    </div>

                    <h3>
                        Progress you can see
                    </h3>

                    <p>

                        Track completed work, identify
                        topics that need attention and
                        reflect on your consistency.

                    </p>

                </div>

                <div class="feature-icon">
                    ↗
                </div>

            </article>


            <!-- FEATURE 5 -->

            <article class="feature-card">

                <div class="feature-text">

                    <div class="feature-number">
                        05 / STAY FLEXIBLE
                    </div>

                    <h3>
                        Flexible rescheduling
                    </h3>

                    <p>

                        Move unfinished tasks and adjust
                        your day when lectures or life
                        get in the way.

                    </p>

                </div>

                <div class="feature-icon">
                    ↻
                </div>

            </article>


            <!-- FEATURE 6 -->

            <article class="feature-card dark">

                <div class="feature-text">

                    <div class="feature-number">
                        06 / FIND YOUR BALANCE
                    </div>

                    <h3>
                        Rest built in
                    </h3>

                    <p>

                        Make space for breaks and personal
                        time instead of treating rest as
                        an afterthought.

                    </p>

                </div>

                <div class="feature-icon">
                    ☾
                </div>

            </article>


        </div>

    </section>


    <!-- CALMER STUDY SECTION -->

    <section class="journey-banner" id="why-gradelift">

        <div>

            <h2>
                A calmer way to study.
            </h2>

            <p>

                GradeLift is built on a simple idea:
                a good study plan should help you learn
                consistently without asking you to fill
                every hour of your day.

                Your plan should support your life,
                not take it over.

            </p>

            <a class="primary-link" href="#get-started">

                Build your study routine →

            </a>

        </div>


        <div class="banner-art">

            <div class="banner-orbit"></div>

            <div class="banner-orbit second"></div>

            <div class="banner-dot">
                ✓
            </div>

        </div>

    </section>


    <!-- HOW IT WORKS -->

    <section id="how-it-works">

        <div class="section-heading">

            <h2>

                Your study journey,

                <span class="highlight">
                    one step at a time.
                </span>

            </h2>

            <p>

                A simple flow to help you move from
                a busy course list to a study plan
                you can actually follow.

            </p>

        </div>


        <div class="steps">


            <article class="step">

                <div class="step-no">
                    01
                </div>

                <h3>
                    Bring in your courses
                </h3>

                <p>

                    Add the courses and topics
                    you're working through.

                </p>

            </article>


            <article class="step">

                <div class="step-no">
                    02
                </div>

                <h3>
                    Map your materials
                </h3>

                <p>

                    Enter pages, slides, videos
                    or question counts.

                </p>

            </article>


            <article class="step">

                <div class="step-no">
                    03
                </div>

                <h3>
                    Shape your day
                </h3>

                <p>

                    Generate a plan that respects
                    your time and study pace.

                </p>

            </article>


            <article class="step">

                <div class="step-no">
                    04
                </div>

                <h3>
                    Keep moving forward
                </h3>

                <p>

                    Track progress and adjust
                    as your schedule changes.

                </p>

            </article>


        </div>

    </section>


    <!-- FINAL CALL TO ACTION -->

    <section class="closing" id="get-started">

        <div>

            <h2>

                Plan with purpose.

                <br>

                Learn at your pace.

            </h2>

            <p>

                Make room for rest, stay aware of
                your progress and take your next
                step with confidence.

            </p>

        </div>


        <a class="primary-link" href="#top">

            Get started →

        </a>

    </section>


    <!-- FOOTER -->

    <footer class="footer">

        <div>

            © 2026 GradeLift. All rights reserved.

        </div>


        <div class="footer-links">

            <a href="#features">
                Features
            </a>

            <a href="#how-it-works">
                How it works
            </a>

            <a href="#top">
                Back to top ↑
            </a>

        </div>

    </footer>


</main>

"""), unsafe_allow_html=True)
