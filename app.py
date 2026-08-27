import streamlit as st
import pandas as pd

from skill_gap import skill_gap_analyzer
from internship_match import internship_matcher
from placement_predictor import predict_placement
from fake_detector import fake_offer_detector


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="AI Career Assistant",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# DESIGN SYSTEM
# =========================================================

st.markdown(
    """
    <style>

    @import url(
        'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700'
        '&family=Space+Grotesk:wght@500;600;700'
        '&display=swap'
    );

    /* ---------- ROOT ---------- */

    :root {
        --bg: #070711;
        --bg-soft: #0b0915;
        --card: #11101d;
        --card-2: #151225;

        --purple: #8b5cf6;
        --purple-light: #c4b5fd;
        --purple-dark: #6d28d9;

        --blue: #3b82f6;
        --green: #10b981;
        --orange: #f97316;
        --red: #fb7185;

        --text: #f5f3ff;
        --muted: #918b9f;

        --border: rgba(167, 139, 250, 0.16);
    }


    /* ---------- GLOBAL ---------- */

    html,
    body,
    [class*="css"] {
        font-family: 'DM Sans', sans-serif !important;
    }

    .stApp {
        background:
            radial-gradient(
                circle at 85% -5%,
                rgba(109, 40, 217, 0.25),
                transparent 28%
            ),
            radial-gradient(
                circle at 10% 100%,
                rgba(59, 130, 246, 0.06),
                transparent 25%
            ),
            var(--bg);
        color: var(--text);
    }


    /* ---------- REMOVE STREAMLIT CHROME ---------- */

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    header {
        background: transparent !important;
    }

    .block-container {
        max-width: 1450px;
        padding: 2.2rem 3rem 3rem 3rem;
    }


    /* ---------- TYPOGRAPHY ---------- */

    h1,
    h2,
    h3 {
        font-family: 'Space Grotesk', sans-serif !important;
        color: var(--text) !important;
    }

    h1 {
        font-size: 2.45rem !important;
        letter-spacing: -1.2px;
        margin-bottom: 0.2rem !important;
    }

    h2 {
        font-size: 1.55rem !important;
    }

    p {
        color: var(--muted);
    }


    /* ---------- SIDEBAR ---------- */

    section[data-testid="stSidebar"] {
        background:
            linear-gradient(
                180deg,
                #0d0a18 0%,
                #080812 100%
            ) !important;

        border-right: 1px solid rgba(167,139,250,0.12);
    }

    section[data-testid="stSidebar"] > div {
        padding: 1.4rem 1rem;
    }

    .brand {
        padding: 0.4rem 0.7rem 0.2rem;
    }

    .brand-name {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.25rem;
        font-weight: 700;
        color: #f5f3ff;
    }

    .brand-name span {
        color: #a78bfa;
    }

    .brand-sub {
        color: #716b7d;
        font-size: 0.72rem;
        margin-top: 3px;
    }

    .nav-label {
        color: #625d6c;
        font-size: 0.65rem;
        font-weight: 700;
        letter-spacing: 1.7px;
        text-transform: uppercase;
        margin: 1.5rem 0 0.5rem 0.6rem;
    }


    /* ---------- SIDEBAR BUTTONS ---------- */

    section[data-testid="stSidebar"] .stButton > button {
        width: 100%;
        border: 1px solid transparent !important;
        background: transparent !important;
        color: #aaa5b5 !important;

        text-align: left !important;

        border-radius: 11px !important;
        padding: 0.7rem 0.85rem !important;

        font-family: 'DM Sans', sans-serif !important;
        font-weight: 500 !important;
        font-size: 0.84rem !important;

        box-shadow: none !important;
        transform: none !important;
    }

    section[data-testid="stSidebar"] .stButton > button:hover {
        background: rgba(139,92,246,0.10) !important;
        border-color: rgba(139,92,246,0.12) !important;
        color: #eeeaff !important;
    }


    /* ---------- GENERAL BUTTONS ---------- */

    .stButton > button {
        border: 1px solid rgba(139,92,246,0.3) !important;

        background:
            linear-gradient(
                135deg,
                #6d28d9,
                #8b5cf6
            ) !important;

        color: white !important;

        border-radius: 11px !important;

        padding: 0.65rem 1.15rem !important;

        font-family: 'DM Sans', sans-serif !important;
        font-weight: 600 !important;

        transition:
            transform 0.15s ease,
            box-shadow 0.15s ease !important;

        box-shadow:
            0 8px 24px rgba(109,40,217,0.2) !important;
    }

    .stButton > button:hover {
        transform: translateY(-1px) !important;

        box-shadow:
            0 12px 30px rgba(109,40,217,0.3) !important;
    }


    /* ---------- INPUTS ---------- */

    .stTextInput input,
    .stTextArea textarea,
    .stNumberInput input {
        background: #0e0c18 !important;

        border: 1px solid #252038 !important;

        border-radius: 11px !important;

        color: #f5f3ff !important;

        font-family: 'DM Sans', sans-serif !important;
    }

    .stTextInput input:focus,
    .stTextArea textarea:focus,
    .stNumberInput input:focus {
        border-color: #8b5cf6 !important;

        box-shadow:
            0 0 0 1px rgba(139,92,246,0.25) !important;
    }

    label {
        color: #aaa5b5 !important;
        font-size: 0.78rem !important;
    }


    /* ---------- CARDS ---------- */

    .card {
        background:
            linear-gradient(
                145deg,
                rgba(18,16,31,0.98),
                rgba(12,10,21,0.98)
            );

        border:
            1px solid var(--border);

        border-radius: 18px;

        padding: 1.35rem;

        box-shadow:
            0 15px 45px rgba(0,0,0,0.15);
    }

    .feature-card {
        min-height: 185px;

        background:
            linear-gradient(
                145deg,
                #12101f,
                #0e0c17
            );

        border:
            1px solid rgba(167,139,250,0.14);

        border-radius: 18px;

        padding: 1.35rem;

        transition:
            transform .2s ease,
            border-color .2s ease;
    }

    .feature-card:hover {
        transform: translateY(-3px);

        border-color:
            rgba(139,92,246,0.4);
    }

    .feature-icon {
        width: 45px;
        height: 45px;

        border-radius: 13px;

        display: flex;
        align-items: center;
        justify-content: center;

        font-size: 21px;

        margin-bottom: 1rem;
    }

    .purple-icon {
        background: rgba(124,58,237,0.2);
    }

    .blue-icon {
        background: rgba(59,130,246,0.18);
    }

    .green-icon {
        background: rgba(16,185,129,0.18);
    }

    .orange-icon {
        background: rgba(249,115,22,0.18);
    }

    .feature-title {
        font-family: 'Space Grotesk', sans-serif;

        color: #f4f1fa;

        font-size: 1rem;

        font-weight: 600;
    }

    .feature-copy {
        color: #817b8c;

        font-size: 0.75rem;

        line-height: 1.55;

        margin-top: 0.4rem;
    }


    /* ---------- METRICS ---------- */

    .metric-card {
        background:
            linear-gradient(
                145deg,
                #12101f,
                #0e0c17
            );

        border: 1px solid rgba(167,139,250,0.14);

        border-radius: 16px;

        padding: 1.2rem;

        min-height: 105px;
    }

    .metric-value {
        font-family: 'Space Grotesk', sans-serif;

        font-size: 1.85rem;

        font-weight: 700;
    }

    .metric-label {
        color: #777181;

        font-size: 0.7rem;

        margin-top: 0.35rem;
    }

    .metric-sub {
        color: #5f596b;

        font-size: 0.66rem;

        margin-top: 0.25rem;
    }


    /* ---------- SECTION ---------- */

    .section-heading {
        font-family: 'Space Grotesk', sans-serif;

        font-size: 1.05rem;

        font-weight: 600;

        color: #f5f3ff;

        margin-bottom: 0.25rem;
    }

    .section-description {
        color: #706a79;

        font-size: 0.73rem;

        margin-bottom: 1rem;
    }

    .eyebrow {
        color: #a78bfa;

        font-size: 0.65rem;

        font-weight: 700;

        letter-spacing: 2px;

        text-transform: uppercase;
    }


    /* ---------- RESULT CARDS ---------- */

    .result-card {
        border-radius: 18px;

        padding: 1.5rem;

        margin-top: 1rem;
    }

    .safe {
        background:
            rgba(16,185,129,0.07);

        border:
            1px solid rgba(16,185,129,0.25);
    }

    .danger {
        background:
            rgba(251,113,133,0.07);

        border:
            1px solid rgba(251,113,133,0.28);
    }

    .result-label {
        font-size: 0.68rem;

        font-weight: 700;

        letter-spacing: 1.2px;
    }

    .result-value {
        font-family: 'Space Grotesk', sans-serif;

        font-size: 2rem;

        font-weight: 700;

        margin-top: 0.35rem;
    }

    .result-description {
        color: #8b8594;

        font-size: 0.75rem;

        line-height: 1.55;

        margin-top: 0.6rem;
    }


    /* ---------- INFO BOX ---------- */

    .info-box {
        background: rgba(139,92,246,0.06);

        border:
            1px solid rgba(139,92,246,0.18);

        border-radius: 15px;

        padding: 1.1rem;

        color: #938da0;

        font-size: 0.74rem;

        line-height: 1.55;
    }


    /* ---------- DIVIDER ---------- */

    hr {
        border-color:
            rgba(167,139,250,0.12) !important;
    }


    /* ---------- MOBILE ---------- */

    @media (max-width: 900px) {

        .block-container {
            padding: 1.5rem 1rem;
        }

        h1 {
            font-size: 2rem !important;
        }

    }

    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# SESSION STATE
# =========================================================

if "page" not in st.session_state:
    st.session_state.page = "Overview"


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown(
        """
        <div class="brand">
            <div class="brand-name">
                <span>✦</span> AI Career Assistant
            </div>

            <div class="brand-sub">
                Your intelligent career companion
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="nav-label">Workspace</div>',
        unsafe_allow_html=True,
    )

    navigation = [
        ("⌂", "Overview"),
        ("◎", "Skill Gap Analyzer"),
        ("▣", "Internship Matcher"),
        ("↗", "Placement Predictor"),
        ("◇", "Fake Offer Detector"),
    ]

    for icon, label in navigation:

        if st.button(
            f"{icon}   {label}",
            key=f"nav_{label}",
            use_container_width=True,
        ):
            st.session_state.page = label
            st.rerun()

    st.markdown(
        '<div class="nav-label">Account</div>',
        unsafe_allow_html=True,
    )

    st.button(
        "▱   Saved Reports",
        key="saved_reports",
        use_container_width=True,
    )

    st.button(
        "⚙   Settings",
        key="settings",
        use_container_width=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="card">

            <div style="
                font-size:25px;
                margin-bottom:10px;
            ">
                🚀
            </div>

            <div style="
                font-family:'Space Grotesk';
                font-weight:600;
                color:#f3effc;
            ">
                Level up your career
            </div>

            <div style="
                color:#716b7d;
                font-size:11px;
                line-height:1.5;
                margin-top:6px;
            ">
                Analyze your profile, discover opportunities
                and make smarter career decisions.
            </div>

        </div>
        """,
        unsafe_allow_html=True,
    )


# =========================================================
# OVERVIEW
# =========================================================

if st.session_state.page == "Overview":

    st.markdown(
        """
        <div class="eyebrow">
            CAREER INTELLIGENCE
        </div>

        <h1>
            Hello, Anoheeta! 👋
        </h1>

        <p style="
            color:#858091;
            font-size:14px;
            margin-top:-4px;
        ">
            Let's build your successful career journey today.
        </p>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # FEATURE CARDS

    feature_cols = st.columns(4, gap="medium")

    features = [
        (
            "🎯",
            "Skill Gap Analyzer",
            "Discover missing skills and identify what to learn next.",
            "Skill Gap Analyzer",
            "purple-icon",
        ),
        (
            "💼",
            "Internship Matcher",
            "Find internship opportunities that fit your profile.",
            "Internship Matcher",
            "blue-icon",
        ),
        (
            "📈",
            "Placement Predictor",
            "Estimate your placement probability from your profile.",
            "Placement Predictor",
            "green-icon",
        ),
        (
            "🛡️",
            "Fake Offer Detector",
            "Check suspicious internship messages before responding.",
            "Fake Offer Detector",
            "orange-icon",
        ),
    ]

    for col, feature in zip(feature_cols, features):

        icon, title, copy, target, icon_class = feature

        with col:

            st.markdown(
                f"""
                <div class="feature-card">

                    <div class="
                        feature-icon
                        {icon_class}
                    ">
                        {icon}
                    </div>

                    <div class="feature-title">
                        {title}
                    </div>

                    <div class="feature-copy">
                        {copy}
                    </div>

                </div>
                """,
                unsafe_allow_html=True,
            )

            if st.button(
                "Open →",
                key=f"open_{target}",
                use_container_width=True,
            ):
                st.session_state.page = target
                st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="section-heading">
            Your Career Snapshot
        </div>

        <div class="section-description">
            A quick view of your current career profile.
        </div>
        """,
        unsafe_allow_html=True,
    )

    metric_cols = st.columns(4, gap="medium")

    metrics = [
        ("78%", "Profile Strength", "Good", "purple"),
        ("24", "Skills Analyzed", "Technical + Soft Skills", "blue"),
        ("12", "Matches Found", "Top opportunities", "green"),
        ("72%", "Placement Readiness", "Good chance", "orange"),
    ]

    for col, (value, label, sub, accent) in zip(
        metric_cols,
        metrics,
    ):

        with col:

            st.markdown(
                f"""
                <div class="metric-card">

                    <div class="
                        metric-value
                        {accent}
                    " style="color:
                        {
                            '#c4b5fd'
                            if accent == 'purple'
                            else '#60a5fa'
                            if accent == 'blue'
                            else '#34d399'
                            if accent == 'green'
                            else '#fb923c'
                        };
                    ">
                        {value}
                    </div>

                    <div class="metric-label">
                        {label}
                    </div>

                    <div class="metric-sub">
                        {sub}
                    </div>

                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<br>", unsafe_allow_html=True)

    left, right = st.columns(
        [1.6, 1],
        gap="medium",
    )

    with left:

        st.markdown(
            """
            <div class="card">

                <div class="section-heading">
                    Skill Distribution
                </div>

                <div class="section-description">
                    Your current profile across key career dimensions.
                </div>
            """,
            unsafe_allow_html=True,
        )

        skill_data = [
            ("Technical Skills", 82),
            ("Problem Solving", 75),
            ("Communication", 70),
            ("Leadership", 65),
            ("Domain Knowledge", 60),
        ]

        for label, value in skill_data:

            st.markdown(
                f"""
                <div style="
                    display:flex;
                    justify-content:space-between;
                    font-size:11px;
                    color:#aaa5b5;
                    margin-top:16px;
                ">

                    <span>{label}</span>
                    <span>{value}%</span>

                </div>

                <div style="
                    height:6px;
                    background:#201c2c;
                    border-radius:10px;
                    margin-top:7px;
                ">

                    <div style="
                        width:{value}%;
                        height:6px;
                        background:
                            linear-gradient(
                                90deg,
                                #6d28d9,
                                #a78bfa
                            );
                        border-radius:10px;
                    ">
                    </div>

                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("</div>", unsafe_allow_html=True)

    with right:

        st.markdown(
            """
            <div class="card" style="
                min-height:310px;
                background:
                    linear-gradient(
                        135deg,
                        rgba(76,29,149,0.28),
                        rgba(17,14,31,0.98)
                    );
            ">

                <div style="
                    color:#8b5cf6;
                    font-size:34px;
                ">
                    “
                </div>

                <div style="
                    font-family:'Space Grotesk';
                    font-size:20px;
                    line-height:1.4;
                    color:#f1eef8;
                    margin-top:5px;
                ">
                    The future depends on
                    what you do today.
                </div>

                <div style="
                    color:#918b9f;
                    font-size:12px;
                    margin-top:12px;
                ">
                    Make the most of your potential.
                </div>

                <div style="
                    margin-top:55px;
                    color:#c4b5fd;
                    font-size:12px;
                ">
                    Keep going. 🚀
                </div>

            </div>
            """,
            unsafe_allow_html=True,
        )


# =========================================================
# SKILL GAP ANALYZER
# =========================================================

elif st.session_state.page == "Skill Gap Analyzer":

    st.markdown(
        """
        <div class="eyebrow">
            CAREER TOOLS
        </div>

        <h1>
            Skill Gap Analyzer
        </h1>

        <p style="
            color:#858091;
            font-size:14px;
        ">
            Understand what skills you already have
            and what you should learn next.
        </p>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    left, right = st.columns(
        [1.2, 0.8],
        gap="large",
    )

    with left:

        st.markdown(
            """
            <div class="card">
            <div class="section-heading">
                Build your career profile
            </div>

            <div class="section-description">
                Enter your skills and select your target role.
            </div>
            """,
            unsafe_allow_html=True,
        )

        skills_input = st.text_input(
            "Your skills",
            placeholder="Python, SQL, Excel, Machine Learning",
        )

        role_input = st.text_input(
            "Target role",
            placeholder="Data Analyst",
        )

        analyze = st.button(
            "Analyze Skill Gap →",
            use_container_width=True,
        )

        st.markdown("</div>", unsafe_allow_html=True)

    with right:

        st.markdown(
            """
            <div class="info-box">

            <b style="color:#c4b5fd;">
            How it works
            </b>

            <br><br>

            Your skills are compared against the
            required skills for your target role.

            <br><br>

            You'll receive:

            <br>
            • Matched skills
            <br>
            • Missing skills
            <br>
            • A clear learning direction

            </div>
            """,
            unsafe_allow_html=True,
        )

    if analyze:

        if not skills_input.strip() or not role_input.strip():

            st.warning(
                "Please enter both your skills and target role."
            )

        else:

            student_skills = [
                skill.strip().lower()
                for skill in skills_input.split(",")
                if skill.strip()
            ]

            matched, missing = skill_gap_analyzer(
                student_skills,
                role_input,
            )

            st.markdown("<br>", unsafe_allow_html=True)

            col1, col2 = st.columns(2)

            with col1:

                st.markdown(
                    f"""
                    <div class="result-card safe">

                        <div class="result-label"
                             style="color:#34d399;">
                            MATCHED SKILLS
                        </div>

                        <div class="result-value">
                            {len(matched)}
                        </div>

                        <div class="result-description">
                            {", ".join(matched)
                            if matched
                            else "No matching skills found yet."}
                        </div>

                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            with col2:

                st.markdown(
                    f"""
                    <div class="result-card danger">

                        <div class="result-label"
                             style="color:#fb7185;">
                            SKILLS TO DEVELOP
                        </div>

                        <div class="result-value">
                            {len(missing)}
                        </div>

                        <div class="result-description">
                            {", ".join(missing)
                            if missing
                            else "You currently cover all listed skills."}
                        </div>

                    </div>
                    """,
                    unsafe_allow_html=True,
                )


# =========================================================
# INTERNSHIP MATCHER
# =========================================================

elif st.session_state.page == "Internship Matcher":

    st.markdown(
        """
        <div class="eyebrow">
            OPPORTUNITY DISCOVERY
        </div>

        <h1>
            Internship Matcher
        </h1>

        <p style="
            color:#858091;
            font-size:14px;
        ">
            Discover opportunities that match your existing skills.
        </p>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="card">

        <div class="section-heading">
            Tell us what you know
        </div>

        <div class="section-description">
            Add your skills separated by commas.
        </div>

        """,
        unsafe_allow_html=True,
    )

    skills_input = st.text_input(
        "Skills",
        placeholder="Python, SQL, Machine Learning, Power BI",
    )

    search = st.button(
        "Find Matching Internships →",
        use_container_width=True,
    )

    st.markdown("</div>", unsafe_allow_html=True)

    if search:

        if not skills_input.strip():

            st.warning(
                "Please enter at least one skill."
            )

        else:

            student_skills = [
                skill.strip().lower()
                for skill in skills_input.split(",")
                if skill.strip()
            ]

            results = internship_matcher(
                student_skills
            )

            st.markdown("<br>", unsafe_allow_html=True)

            st.markdown(
                f"""
                <div class="section-heading">
                    {len(results)} opportunities found
                </div>

                <div class="section-description">
                    Ranked by skill compatibility.
                </div>
                """,
                unsafe_allow_html=True,
            )

            if not results:

                st.info(
                    "No internships currently meet the matching threshold."
                )

            else:

                for item in results:

                    st.markdown(
                        f"""
                        <div class="card"
                             style="margin-bottom:12px;">

                            <div style="
                                display:flex;
                                justify-content:space-between;
                                align-items:center;
                            ">

                                <div>

                                    <div style="
                                        color:#f3f0f8;
                                        font-family:
                                            'Space Grotesk';
                                        font-size:15px;
                                        font-weight:600;
                                    ">
                                        {item['role']}
                                    </div>

                                    <div style="
                                        color:#777181;
                                        font-size:11px;
                                        margin-top:4px;
                                    ">
                                        {item['company']}
                                    </div>

                                </div>

                                <div style="
                                    color:#c4b5fd;
                                    font-family:'Space Grotesk';
                                    font-size:19px;
                                    font-weight:700;
                                ">
                                    {item['match']}%
                                </div>

                            </div>

                            <div style="
                                margin-top:14px;
                                color:#777181;
                                font-size:11px;
                            ">
                                Match score
                            </div>

                        </div>
                        """,
                        unsafe_allow_html=True,
                    )


# =========================================================
# PLACEMENT PREDICTOR
# =========================================================

elif st.session_state.page == "Placement Predictor":

    st.markdown(
        """
        <div class="eyebrow">
            PREDICTIVE INTELLIGENCE
        </div>

        <h1>
            Placement Predictor
        </h1>

        <p style="
            color:#858091;
            font-size:14px;
        ">
            Estimate your placement probability
            from your current academic and project profile.
        </p>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3, gap="medium")

    with c1:

        cgpa = st.number_input(
            "CGPA",
            min_value=0.0,
            max_value=10.0,
            value=7.5,
            step=0.1,
        )

    with c2:

        skills_count = st.number_input(
            "Number of skills",
            min_value=0,
            max_value=100,
            value=8,
            step=1,
        )

    with c3:

        projects = st.number_input(
            "Projects completed",
            min_value=0,
            max_value=50,
            value=3,
            step=1,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    predict = st.button(
        "Predict Placement →",
        use_container_width=True,
    )

    if predict:

        probability = predict_placement(
            skills_count,
            cgpa,
            projects,
        )

        if probability >= 70:

            level = "Strong probability"
            color = "#34d399"

        elif probability >= 40:

            level = "Moderate probability"
            color = "#fb923c"

        else:

            level = "Needs improvement"
            color = "#fb7185"

        st.markdown(
            f"""
            <div class="result-card"
                 style="
                    background:
                        linear-gradient(
                            135deg,
                            rgba(124,58,237,0.10),
                            rgba(17,14,31,0.98)
                        );

                    border:
                        1px solid rgba(139,92,246,0.3);
                 ">

                <div class="result-label"
                     style="color:#a78bfa;">
                    PREDICTED PLACEMENT PROBABILITY
                </div>

                <div class="result-value"
                     style="color:{color};">
                    {probability}%
                </div>

                <div style="
                    font-family:'Space Grotesk';
                    font-size:14px;
                    color:#f3f0f8;
                    margin-top:5px;
                ">
                    {level}
                </div>

                <div class="result-description">

                    This prediction is based on the
                    current placement model and your
                    submitted profile.

                    <br><br>

                    Improve your skills, projects and
                    interview preparation to strengthen
                    your overall profile.

                </div>

            </div>
            """,
            unsafe_allow_html=True,
        )


# =========================================================
# FAKE OFFER DETECTOR
# =========================================================

elif st.session_state.page == "Fake Offer Detector":

    st.markdown(
        """
        <div class="eyebrow">
            SAFETY INTELLIGENCE
        </div>

        <h1>
            Fake Internship Detector
        </h1>

        <p style="
            color:#858091;
            font-size:14px;
        ">
            Analyze an internship message before you respond,
            pay money or share personal information.
        </p>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="card">

        <div class="section-heading">
            Paste the internship message
        </div>

        <div class="section-description">
            The NLP model will classify the message
            as likely fake or genuine.
        </div>

        """,
        unsafe_allow_html=True,
    )

    message = st.text_area(
        "Message",
        height=220,
        placeholder=(
            "Paste the complete internship or "
            "recruitment message here..."
        ),
        label_visibility="collapsed",
    )

    analyze = st.button(
        "Analyze Message →",
        use_container_width=True,
    )

    st.markdown("</div>", unsafe_allow_html=True)

    if analyze:

        if not message.strip():

            st.warning(
                "Please paste an internship message first."
            )

        else:

            result = fake_offer_detector(message)

            is_fake = (
                "fake" in result.lower()
                or "suspicious" in result.lower()
            )

            if is_fake:

                st.markdown(
                    f"""
                    <div class="result-card danger">

                        <div class="result-label"
                             style="color:#fb7185;">
                            ⚠ HIGH RISK
                        </div>

                        <div class="result-value"
                             style="color:#fda4af;">
                            {result}
                        </div>

                        <div class="result-description">

                            <b style="color:#e5e0ea;">
                            Recommended action
                            </b>

                            <br><br>

                            Do not make payments or share
                            sensitive information.

                            Verify the employer through
                            its official website and
                            legitimate recruitment channels.

                        </div>

                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            else:

                st.markdown(
                    f"""
                    <div class="result-card safe">

                        <div class="result-label"
                             style="color:#34d399;">
                            ✓ LIKELY GENUINE
                        </div>

                        <div class="result-value"
                             style="color:#6ee7b7;">
                            {result}
                        </div>

                        <div class="result-description">

                            <b style="color:#e5e0ea;">
                            Important
                            </b>

                            <br><br>

                            A model prediction is not proof
                            that an opportunity is legitimate.

                            Independently verify the company,
                            recruiter and internship details.

                        </div>

                    </div>
                    """,
                    unsafe_allow_html=True,
                )


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    """
    <div style="
        text-align:center;
        color:#4e4958;
        font-size:10px;
        margin-top:45px;
        padding-top:20px;
        border-top:1px solid rgba(167,139,250,.08);
    ">
        AI Career Assistant · Intelligent tools for smarter
        career decisions
    </div>
    """,
    unsafe_allow_html=True,
)

