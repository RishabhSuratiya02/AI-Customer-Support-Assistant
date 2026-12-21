import os
import re
import uuid

import requests
import streamlit as st

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="TechStore Support",
    page_icon="🎧",
    layout="centered",
    initial_sidebar_state="expanded",
)

# -------------------------------
# Backend Configuration
# -------------------------------
API_URL = os.getenv("API_URL")

if not API_URL:
    try:
        API_URL = st.secrets["API_URL"]
    except (KeyError, FileNotFoundError):
        API_URL = "http://127.0.0.1:8000/chat/"

SUGGESTIONS = [
    ("📦", "Where is my order?"),
    ("↩️", "How do I return a product?"),
    ("🛡️", "What does the warranty cover?"),
    ("🎧", "Help me choose headphones"),
]
# -------------------------------
# Themes
# -------------------------------
THEMES = {
    "dark": {
        "bg": "#0B0F1A",
        "surface": "#131A2A",
        "surface2": "#1A2338",
        "ink": "#E8ECF5",
        "muted": "#8D98B0",
        "line": "#25304A",
        "accent": "#6C97FF",
        "accent_soft": "#1B2748",
        "user_bg": "#2B4FD8",
        "user_text": "#FFFFFF",
        "ok_bg": "#10382C",
        "ok_text": "#5FD6A6",
        "warn_bg": "#3D2A12",
        "warn_text": "#F5A35B",
        "scheme": "dark",
    },
    "light": {
        "bg": "#EEF1F6",
        "surface": "#FFFFFF",
        "surface2": "#F4F6FA",
        "ink": "#101828",
        "muted": "#5B6577",
        "line": "#DDE3EC",
        "accent": "#1F4BFF",
        "accent_soft": "#E4EAFF",
        "user_bg": "#101828",
        "user_text": "#F5F7FB",
        "ok_bg": "#DDF5EC",
        "ok_text": "#12805C",
        "warn_bg": "#FFEBD6",
        "warn_text": "#B54708",
        "scheme": "light",
    },
}

STATIC_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;700;800&family=DM+Sans:wght@400;500;600&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'DM Sans', system-ui, sans-serif;
}
.stApp { background: var(--bg); color: var(--ink); }
.stApp p, .stApp li, .stApp label, .stApp span, .stApp h1, .stApp h2, .stApp h3,
[data-testid="stWidgetLabel"] p, [data-testid="stCaptionContainer"] { color: var(--ink); }
[data-testid="stCaptionContainer"] { color: var(--muted); }

#MainMenu, footer { visibility: hidden; }
header[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebarCollapseButton"] button,
[data-testid="stExpandSidebarButton"],
[data-testid="stExpandSidebarButton"] * { color: var(--ink); }

.block-container { padding-top: 2.2rem; padding-bottom: 7rem; max-width: 760px; }

/* ---------- Hero / header ---------- */
.hero { padding: 1.2rem 0 1.4rem 0; }
.hero h1 {
    font-family: 'Bricolage Grotesque', sans-serif;
    font-weight: 800; font-size: 2.5rem; line-height: 1.1;
    letter-spacing: -0.02em; margin: 0 0 .6rem 0; padding: 0; color: var(--ink);
}
.hero p { color: var(--muted) !important; font-size: 1.05rem; max-width: 46ch; margin: 0; }

.topbar { padding: .2rem 0 1rem 0; border-bottom: 1px solid var(--line); margin-bottom: 1rem; }
.topbar .name { font-family: 'Bricolage Grotesque', sans-serif; font-weight: 700; font-size: 1.25rem; color: var(--ink); }
.topbar .sub { color: var(--muted); font-size: .85rem; }

/* ---------- Buttons (main + sidebar) ---------- */
.stButton > button {
    background: var(--surface);
    color: var(--ink);
    border: 1px solid var(--line);
    border-radius: 12px;
    padding: .8rem 1rem;
    font-weight: 500;
    min-height: 3rem;
    transition: border-color .15s, background .15s;
}
.stButton > button p { color: var(--ink); }
.stButton > button:hover { border-color: var(--accent); background: var(--accent-soft); }
.stButton > button:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
div[data-testid="stMain"] .stButton > button { text-align: left; justify-content: flex-start; }

/* ---------- Chat messages ---------- */
[data-testid="stChatMessage"] {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: .9rem 1.1rem;
    margin-bottom: .8rem;
    gap: .8rem;
}
[data-testid="stChatMessage"] p { line-height: 1.6; }

[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
    background: var(--user-bg);
    border-color: var(--user-bg);
    flex-direction: row-reverse;
    margin-left: 18%;
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) * { color: var(--user-text); }
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
    border-left: 3px solid var(--accent);
    margin-right: 10%;
}

/* ---------- Inputs ---------- */
[data-testid="stBottom"], [data-testid="stBottom"] > div { background: var(--bg); }
[data-testid="stChatInput"] {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: 14px;
}
[data-testid="stChatInput"]:focus-within { border-color: var(--accent); }
[data-testid="stChatInput"] textarea { color: var(--ink); background: transparent; }
[data-testid="stChatInput"] textarea::placeholder { color: var(--muted); }

[data-baseweb="input"], [data-baseweb="base-input"] { background: var(--surface2); border-radius: 10px; }
[data-baseweb="input"] input { color: var(--ink); background: var(--surface2); }
[data-baseweb="input"] input::placeholder { color: var(--muted); }

/* ---------- Expander / code ---------- */
[data-testid="stExpander"] {
    background: var(--surface2);
    border: 1px solid var(--line);
    border-radius: 10px;
}
[data-testid="stExpander"] summary, [data-testid="stExpander"] summary * { color: var(--ink); }
[data-testid="stCode"] pre, [data-testid="stCode"] code { background: var(--surface2); color: var(--ink); }
hr { border-color: var(--line); }

.src-chip {
    display: inline-block; background: var(--accent-soft); color: var(--accent);
    border-radius: 999px; padding: .2rem .7rem; margin: .15rem .3rem .15rem 0;
    font-size: .8rem; font-weight: 500;
}

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"] { background: var(--surface); border-right: 1px solid var(--line); }
.brand { font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 1.45rem; margin-bottom: .1rem; color: var(--ink); }
.brand-sub { color: var(--muted); font-size: .9rem; margin-bottom: .4rem; }
.side-label { font-weight: 600; font-size: .9rem; margin: .2rem 0 .4rem 0; color: var(--ink); }
.badge { display: inline-block; border-radius: 999px; padding: .15rem .65rem; font-size: .8rem; font-weight: 600; margin-top: .3rem; }
.badge.ok { background: var(--ok-bg); color: var(--ok-text); }
.badge.warn { background: var(--warn-bg); color: var(--warn-text); }
.footnote { color: var(--muted); font-size: .78rem; }

@media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
@media (max-width: 640px) {
    .hero h1 { font-size: 1.9rem; }
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) { margin-left: 0; }
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) { margin-right: 0; }
}
"""


def apply_theme(name: str) -> None:
    t = THEMES[name]
    variables = f"""
    :root {{
        --bg: {t['bg']}; --surface: {t['surface']}; --surface2: {t['surface2']};
        --ink: {t['ink']}; --muted: {t['muted']}; --line: {t['line']};
        --accent: {t['accent']}; --accent-soft: {t['accent_soft']};
        --user-bg: {t['user_bg']}; --user-text: {t['user_text']};
        --ok-bg: {t['ok_bg']}; --ok-text: {t['ok_text']};
        --warn-bg: {t['warn_bg']}; --warn-text: {t['warn_text']};
        color-scheme: {t['scheme']};
    }}
    """
    st.markdown(f"<style>{variables}{STATIC_CSS}</style>", unsafe_allow_html=True)


# -------------------------------
# Session State Initialization
# -------------------------------
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []

if "customer_email" not in st.session_state:
    st.session_state.customer_email = ""

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True  # dark by default


def is_valid_email(value: str) -> bool:
    return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", value))


# -------------------------------
# Sidebar
# -------------------------------
with st.sidebar:
    st.markdown('<div class="brand">🎧 TechStore</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="brand-sub">Support for orders, returns, warranty and product help.</div>',
        unsafe_allow_html=True,
    )

    st.toggle("🌙 Dark mode", key="dark_mode")

    st.divider()

    st.markdown('<div class="side-label">Your account</div>', unsafe_allow_html=True)
    customer_email = st.text_input(
        "Registered email",
        value=st.session_state.customer_email,
        placeholder="name@example.com",
        label_visibility="collapsed",
    )
    st.session_state.customer_email = customer_email.strip()

    email = st.session_state.customer_email
    if not email:
        st.markdown(
            '<span class="badge warn">Add your email to check orders</span>',
            unsafe_allow_html=True,
        )
    elif is_valid_email(email):
        st.markdown('<span class="badge ok">Email saved</span>', unsafe_allow_html=True)
    else:
        st.markdown(
            '<span class="badge warn">Check the email format</span>',
            unsafe_allow_html=True,
        )

    st.divider()

    if st.button("New conversation", use_container_width=True):
        st.session_state.session_id = str(uuid.uuid4())
        st.session_state.messages = []
        st.rerun()

    with st.expander("Session details"):
        st.caption("Session ID")
        st.code(st.session_state.session_id)

    st.markdown(
        '<div class="footnote">Powered by LangGraph, RAG and FastAPI</div>',
        unsafe_allow_html=True,
    )

# Apply theme after the toggle has been read
apply_theme("dark" if st.session_state.dark_mode else "light")

# -------------------------------
# Input handling (typed or suggestion click)
# -------------------------------
typed_question = st.chat_input("Ask about an order, return, warranty or product...")
user_question = typed_question or st.session_state.pop("pending_question", None)

if user_question:
    st.session_state.messages.append({"role": "user", "content": user_question})

# -------------------------------
# Header / Empty state
# -------------------------------
if not st.session_state.messages:
    st.markdown(
        """
        <div class="hero">
            <h1>Hi, how can we help with your order?</h1>
            <p>Ask about delivery, returns, warranty or which product suits you.
            Answers come from TechStore's own policies and product pages.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(2)
    for i, (icon, text) in enumerate(SUGGESTIONS):
        with cols[i % 2]:
            if st.button(f"{icon}  {text}", key=f"sugg_{i}", use_container_width=True):
                st.session_state.pending_question = text
                st.rerun()
else:
    st.markdown(
        """
        <div class="topbar">
            <div class="name">TechStore Support</div>
            <div class="sub">AI assistant, usually replies in a few seconds</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_sources(sources):
    if not sources:
        return
    with st.expander(f"Sources ({len(sources)})"):
        chips = "".join(f'<span class="src-chip">{s}</span>' for s in sources)
        st.markdown(chips, unsafe_allow_html=True)


# -------------------------------
# Display chat history
# -------------------------------
AVATARS = {"user": "🙂", "assistant": "🎧"}

for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar=AVATARS.get(message["role"])):
        st.markdown(message["content"])
        if message["role"] == "assistant":
            render_sources(message.get("sources", []))

# -------------------------------
# Call backend for the new question
# -------------------------------

if user_question:
    # st.session_state.messages.append({
    #     "role": "user",
    #     "content": user_question
    # })

    # st.write("DEBUG - Total Messages:", len(st.session_state.messages))

    # st.write(
    #     "DEBUG - Message Roles:",
    #     [msg["role"] for msg in st.session_state.messages]
    # )

    # st.write("DEBUG - Complete Message History:")

    # for msg in st.session_state.messages:
    #     st.write(msg["role"], ":", msg["content"])

    ticket_confirmed = False
    ticket_cancelled = False

    escalation_confirmed = False

    previous_assistant_message = None

    if len(st.session_state.messages) >= 2:
        previous_assistant_message = st.session_state.messages[-2]

        if (
            previous_assistant_message["role"] == "assistant"
            and "Would you like me to create this support ticket?"
            in previous_assistant_message["content"]
        ):
            user_reply = user_question.lower().strip()

            # Detect cancellation
            ticket_cancelled = bool(
                re.search(
                    r"\b(no|nope|cancel|cancel it|don't create|do not create|"
                    r"don't proceed|stop)\b",
                    user_reply
                )
            )

            # Detect confirmation only if not cancelled
            if not ticket_cancelled:
                ticket_confirmed = bool(
                    re.search(
                        r"\b(yes|yeah|yep|sure|confirm|confirmed|proceed|"
                        r"create it|go ahead|please do)\b",
                        user_reply
                    )
                )
    # Detect escalation confirmation
    if (
        previous_assistant_message
        and previous_assistant_message["role"] == "assistant"
        and "Would you like me to submit this escalation"
        in previous_assistant_message["content"]
    ):
        escalation_confirmed = bool(
            re.search(
                r"\b(yes|yeah|yep|sure|confirm|confirmed|proceed|"
                r"submit it|go ahead|please do)\b",
                user_question.lower()
            )
        )
    ticket_match = re.search(
            r"\bticket\s*(?:id|number)?\s*(?:is|:|#)?\s*(\d+)\b",
            user_question,
            re.IGNORECASE
            )

    ticket_id = int(ticket_match.group(1)) if ticket_match else None

    escalation_match = re.search(
        r"\bescalation\s*(?:id|number)?\s*(?:is|:|#)?\s*(\d+)\b",
        user_question,
        re.IGNORECASE
    )

    escalation_id = (
        int(escalation_match.group(1))
        if escalation_match else None
    )

    payload = {
        "question": user_question,
        "session_id": st.session_state.session_id,
        "customer_email": st.session_state.customer_email or None,
        "ticket_id": ticket_id,
        "ticket_confirmed": ticket_confirmed,
        "ticket_cancelled": ticket_cancelled,
        "escalation_confirmed": escalation_confirmed,
        "escalation_id": escalation_id,
    }

    # DEBUG OUTPUT
    # st.write("DEBUG - Ticket Confirmed:", ticket_confirmed)
    # st.write("DEBUG - Ticket Cancelled:", ticket_cancelled)

    # st.write(
    #     "DEBUG - Previous Assistant Message:",
    #     previous_assistant_message["content"]
    #     if previous_assistant_message
    #     and previous_assistant_message["role"] == "assistant"
    #     else "Not found"
    # )

    # st.write("DEBUG - API Payload:", payload)

    answer = ""
    sources = []

    with st.chat_message("assistant", avatar=AVATARS["assistant"]):
        with st.spinner("Looking that up..."):
            try:
                response = requests.post(
                    API_URL,
                    json=payload,
                    timeout=120
                )
                response.raise_for_status()
                data = response.json()

                answer = data.get(
                    "answer",
                    "Sorry, no response was generated."
                )
                st.markdown(answer)

                raw_sources = data.get("sources", [])

                seen = set()

                for source in raw_sources:
                    if isinstance(source, dict):
                        filename = source.get(
                            "filename",
                            "Unknown source"
                        )
                        page = source.get("page")

                        name = (
                            f"{filename} (Page {page})"
                            if page else filename
                        )
                    else:
                        name = str(source)

                    if name not in seen:
                        seen.add(name)
                        sources.append(name)

                render_sources(sources)

            except requests.exceptions.ConnectionError:
                answer = (
                    "Can't reach the support server. "
                    "Start the FastAPI backend and try again."
                )
                st.error(answer)

            except requests.exceptions.Timeout:
                answer = "The request took too long. Please try again."
                st.error(answer)

            except requests.exceptions.HTTPError:
                answer = "The server returned an error. Please try again."
                st.error(answer)

            except requests.exceptions.RequestException:
                answer = (
                    "Something went wrong while contacting the server."
                )
                st.error(answer)

            except Exception:
                answer = "An unexpected error occurred."
                st.error(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources
    })
