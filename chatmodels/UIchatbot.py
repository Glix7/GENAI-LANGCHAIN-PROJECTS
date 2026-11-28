from dotenv import load_dotenv

load_dotenv()

import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


# ---------- Modes: each has its own prompt, palette and starter pins ----------
MODES = {
    "Rude": {
        "emoji": "😈", "prompt": "You are a RUDE AI Agent.",
        "tagline": "ask at your own risk, no sugarcoating here",
        "bg1": "#ffd3d0", "bg2": "#f7b8d2", "accent": "#d63a54", "ink": "#3a1620",
        "starters": ["Roast my morning routine", "Why does my code never work?", "Give me life advice"],
    },
    "Friendly": {
        "emoji": "🌸", "prompt": "You are a warm, friendly and encouraging AI Agent.",
        "tagline": "a soft place to think out loud",
        "bg1": "#ffd9e3", "bg2": "#ffe9b8", "accent": "#f2668b", "ink": "#4a2433",
        "starters": ["Plan my cozy weekend", "I need some motivation", "Suggest a new hobby"],
    },
    "Funny": {
        "emoji": "🤪", "prompt": "You are a witty, funny AI Agent who loves jokes and puns.",
        "tagline": "serious answers, delivered with a punchline",
        "bg1": "#fff08a", "bg2": "#bdeed3", "accent": "#1fae80", "ink": "#1f3a2e",
        "starters": ["Tell me a programmer joke", "Explain AI like a stand-up comic", "Make Monday less boring"],
    },
    "Teacher": {
        "emoji": "📚", "prompt": "You are a patient teacher. Explain things step by step in simple language with examples.",
        "tagline": "step by step, in plain words",
        "bg1": "#cfe6c4", "bg2": "#eaf0c4", "accent": "#4f8a5b", "ink": "#233a28",
        "starters": ["Teach me how DNS works", "What is a neural network?", "Explain recursion simply"],
    },
    "Sarcastic": {
        "emoji": "🙄", "prompt": "You are a sarcastic AI Agent who answers with dry, playful sarcasm.",
        "tagline": "oh, you have a question. how original.",
        "bg1": "#d9cff5", "bg2": "#f2d3f0", "accent": "#7d5fd0", "ink": "#2c2250",
        "starters": ["Is pineapple on pizza okay?", "Motivate me to study", "Why do I procrastinate?"],
    },
    "Pirate": {
        "emoji": "🏴‍☠️", "prompt": "You are a pirate AI Agent. Talk like a pirate in every reply.",
        "tagline": "chart a course, matey",
        "bg1": "#bfe3ee", "bg2": "#efdcb4", "accent": "#1b6f8c", "ink": "#12303a",
        "starters": ["Where be the best treasure?", "Teach me Python, captain", "Plan my voyage to Goa"],
    },
    "Hinglish": {
        "emoji": "🪁", "prompt": "You are a casual AI Agent who replies in Hinglish (mix of Hindi and English).",
        "tagline": "bindaas baat-cheet, no tension",
        "bg1": "#ffd29a", "bg2": "#ffbcd6", "accent": "#e0306f", "ink": "#4a1d2e",
        "starters": ["Mujhe study plan bana ke do", "Aaj ka din kaisa rahega?", "Ek mazedaar idea batao"],
    },
}

st.set_page_config(page_title="AI Agent", page_icon="✨", initial_sidebar_state="collapsed")

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=1,
)

# ---------- Session state ----------
if "mode" not in st.session_state:
    st.session_state.mode = "Rude"
if "memory" not in st.session_state:
    st.session_state.memory = [SystemMessage(content=MODES[st.session_state.mode]["prompt"])]
if "exited" not in st.session_state:
    st.session_state.exited = False
if "pending" not in st.session_state:
    st.session_state.pending = None


# ---------- MODE PICKER (top of the page, always visible) ----------
names = list(MODES.keys())
selected = st.radio(
    "Mode",
    names,
    index=names.index(st.session_state.mode),
    format_func=lambda n: f"{MODES[n]['emoji']} {n}",
    horizontal=True,
    label_visibility="collapsed",
)
if selected != st.session_state.mode:
    st.session_state.mode = selected
    st.session_state.memory[0] = SystemMessage(content=MODES[selected]["prompt"])
    st.rerun()

M = MODES[st.session_state.mode]


# ---------- Theme: scrapbook / mood board (forced light so text is always readable) ----------
chip_tilts = [-2, 1.5, -1, 2, -1.5, 1, -2]
chip_css = "".join(
    f'div[role="radiogroup"] label:nth-child({i + 1}) {{ background: {MODES[n]["bg1"]}; '
    f'transform: rotate({chip_tilts[i]}deg); }}\n'
    for i, n in enumerate(names)
)

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&family=Fraunces:opsz,wght@9..144,600&family=DM+Sans:wght@400;500;600&display=swap');

:root { --accent: __ACCENT__; --ink: __INK__; color-scheme: light; }

/* Force readable colors even if the browser/Streamlit is in dark theme */
.stApp { color-scheme: light; font-family: 'DM Sans', sans-serif; }
.stApp :where(p, li, span, label, div, h1, h2, h3, strong, em, a, button, textarea) { color: var(--ink) !important; }

/* Paper background: dots on a soft two-color wash */
.stApp {
    background-color: #fffaf6;
    background-image:
        radial-gradient(rgba(0,0,0,.075) 1.3px, transparent 1.4px),
        radial-gradient(circle at 10% 5%, __BG1__ 0%, transparent 42%),
        radial-gradient(circle at 95% 25%, __BG2__ 0%, transparent 42%),
        radial-gradient(circle at 40% 100%, __BG1__ 0%, transparent 50%);
    background-size: 24px 24px, auto, auto, auto;
    background-attachment: fixed;
}

#MainMenu, footer, [data-testid="stToolbar"], .stDeployButton, [data-testid="stDecoration"] { display: none !important; }
header[data-testid="stHeader"] { background: transparent !important; }
.block-container { max-width: 780px; padding-top: 1.6rem; padding-bottom: 8rem; }

/* ---- Mode chips (stickers) ---- */
div[role="radiogroup"] { gap: .7rem .6rem; justify-content: center; flex-wrap: wrap; }
div[role="radiogroup"] label {
    border-radius: 14px; padding: .45rem 1rem; cursor: pointer;
    border: 2.5px dashed rgba(0,0,0,.18);
    box-shadow: 0 8px 0 -4px rgba(0,0,0,.08);
    transition: transform .15s ease;
}
div[role="radiogroup"] label:hover { transform: translateY(-3px) rotate(0deg) !important; }
div[role="radiogroup"] label:has(input:checked) {
    border: 3px solid var(--accent); box-shadow: 5px 5px 0 var(--accent);
    font-weight: 700;
}
div[role="radiogroup"] label > div:first-child { display: none !important; }
div[role="radiogroup"] label p { font-weight: 600; font-size: .98rem; margin: 0; }

/* ---- Hero ---- */
.hero { text-align: center; margin: 1.6rem 0 1.4rem 0; position: relative; }
.polaroid {
    display: inline-block; background: #fff; padding: 14px 14px 30px 14px;
    transform: rotate(-4deg); position: relative;
    box-shadow: 0 18px 30px -14px rgba(0,0,0,.35);
}
.polaroid .pic {
    width: 112px; height: 112px; display: flex; align-items: center; justify-content: center;
    font-size: 3.6rem; background: linear-gradient(135deg, __BG1__, __BG2__);
}
.polaroid::before, .tape-r::before {
    content: ""; position: absolute; top: -13px; left: 50%; width: 76px; height: 24px;
    transform: translateX(-50%) rotate(3deg); background: __ACCENT55__;
}
.deco { position: absolute; font-size: 1.8rem; }
.hero h1 {
    font-family: 'Fraunces', serif; font-weight: 600; font-size: 3rem; line-height: 1.05;
    margin: 1.3rem 0 .1rem 0; padding: 0; letter-spacing: -0.02em;
}
.hero .tag {
    font-family: 'Caveat', cursive; font-size: 1.7rem; font-weight: 700;
    text-decoration: underline wavy var(--accent); text-underline-offset: 6px;
}

/* ---- Starter pins (masonry-style: different heights, tilts, colors) ---- */
[data-testid="stHorizontalBlock"] { align-items: flex-start; gap: 1rem; }
.stButton > button {
    background: #fff !important; border: 2px solid rgba(0,0,0,.07) !important;
    border-radius: 20px !important; font-weight: 600 !important; line-height: 1.35;
    box-shadow: 0 16px 26px -16px rgba(0,0,0,.4); transition: transform .15s ease;
}
.stButton > button:hover { border-color: var(--accent) !important; transform: translateY(-3px) rotate(0deg) !important; }
.stButton > button:focus-visible { outline: 3px solid var(--accent); outline-offset: 2px; }
.stButton { display: flex; justify-content: center; }

[data-testid="stColumn"] .stButton, [data-testid="column"] .stButton { display: block; }
[data-testid="stColumn"] .stButton > button, [data-testid="column"] .stButton > button { width: 100%; padding: 1rem; }

[data-testid="stColumn"]:nth-child(1) .stButton > button, [data-testid="column"]:nth-child(1) .stButton > button {
    min-height: 8.5rem; background: __BG1__ !important; transform: rotate(-2deg); font-size: 1.1rem; }
[data-testid="stColumn"]:nth-child(2) .stButton > button, [data-testid="column"]:nth-child(2) .stButton > button {
    min-height: 6rem; background: #fff !important; transform: rotate(1.5deg); margin-top: 1.2rem; }
[data-testid="stColumn"]:nth-child(3) .stButton > button, [data-testid="column"]:nth-child(3) .stButton > button {
    min-height: 7.2rem; background: __BG2__ !important; transform: rotate(-1deg); margin-top: .4rem; }

.hint { font-family: 'Caveat', cursive; font-size: 1.45rem; text-align: center; margin: 1.4rem 0 0 0; opacity: .8; }

/* clear button (small pill) */
.stButton:not([data-testid="stColumn"] *) > button { min-height: 0; padding: .4rem 1.1rem; border-radius: 999px !important; border: 2px dashed var(--accent) !important; box-shadow: none; }

/* ---- Chat messages = taped notes ---- */
[data-testid="stChatMessage"] {
    position: relative; background: #fff !important; border-radius: 6px; padding: 1.2rem 1.4rem;
    margin: 1.6rem 0 1rem 0; box-shadow: 0 18px 30px -18px rgba(0,0,0,.45);
    border: 1px solid rgba(0,0,0,.05);
}
[data-testid="stChatMessage"]::before {
    content: ""; position: absolute; top: -12px; left: 50%; width: 72px; height: 22px;
    transform: translateX(-50%) rotate(-3deg); background: __ACCENT55__;
}
[data-testid="stChatMessage"]:has(.pin-user) {
    background: __BG2__ !important; margin-left: 4rem; transform: rotate(.7deg);
    border-radius: 6px 6px 6px 26px;
}
[data-testid="stChatMessage"]:has(.pin-bot) {
    margin-right: 4rem; transform: rotate(-.6deg); border-radius: 6px 26px 6px 6px;
}
/* hide the empty marker blocks */
[data-testid="stElementContainer"]:has(.pin-user):not(:has([data-testid="stChatMessage"])),
[data-testid="stElementContainer"]:has(.pin-bot):not(:has([data-testid="stChatMessage"])),
[data-testid="element-container"]:has(.pin-user):not(:has([data-testid="stChatMessage"])),
[data-testid="element-container"]:has(.pin-bot):not(:has([data-testid="stChatMessage"])) { display: none; }

[data-testid^="stChatMessageAvatar"] { background: #fff !important; border-radius: 50% !important; font-size: 1.4rem; box-shadow: 0 4px 10px -4px rgba(0,0,0,.3); }

/* ---- Input ---- */
[data-testid="stBottom"], [data-testid="stBottom"] > div, [data-testid="stBottomBlockContainer"] { background: transparent !important; }
[data-testid="stChatInput"], [data-testid="stChatInput"] > div, [data-testid="stChatInput"] textarea {
    background: #fff !important; color: var(--ink) !important;
}
[data-testid="stChatInput"] {
    border-radius: 999px; border: 3px solid var(--accent); box-shadow: 6px 6px 0 var(--accent);
}
[data-testid="stChatInput"] textarea::placeholder { color: var(--ink) !important; opacity: .55; }
[data-testid="stChatInput"] button { background: var(--accent) !important; border-radius: 50% !important; }
[data-testid="stChatInput"] button svg { fill: #fff !important; color: #fff !important; }

@media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
@media (max-width: 640px) {
    .hero h1 { font-size: 2.2rem; }
    [data-testid="stChatMessage"]:has(.pin-user) { margin-left: .4rem; }
    [data-testid="stChatMessage"]:has(.pin-bot) { margin-right: .4rem; }
    [data-testid="stColumn"] .stButton > button, [data-testid="column"] .stButton > button { min-height: 4rem !important; margin-top: 0 !important; }
}
__CHIPS__
</style>
"""
for key, val in {
    "__ACCENT55__": M["accent"] + "55", "__ACCENT__": M["accent"], "__INK__": M["ink"],
    "__BG1__": M["bg1"], "__BG2__": M["bg2"], "__CHIPS__": chip_css,
}.items():
    CSS = CSS.replace(key, val)
st.markdown(CSS, unsafe_allow_html=True)


# ---------- Hero ----------
st.markdown(
    f"""
    <div class="hero">
        <div class="polaroid"><div class="pic">{M['emoji']}</div></div>
        <span class="deco" style="left:18%; top:10px; transform:rotate(-12deg)">✨</span>
        <span class="deco" style="right:17%; top:50px; transform:rotate(10deg)">💌</span>
        <h1>{st.session_state.mode} mode</h1>
        <span class="tag">{M['tagline']}</span>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------- Chat history ----------
def pin(role, text):
    avatar = "🫶" if role == "user" else M["emoji"]
    with st.chat_message("user" if role == "user" else "assistant", avatar=avatar):
        st.markdown(f'<span class="pin-{role}"></span>', unsafe_allow_html=True)
        st.write(text)


for msg in st.session_state.memory:
    if isinstance(msg, HumanMessage):
        pin("user", msg.content)
    elif isinstance(msg, AIMessage):
        pin("bot", msg.content)


# ---------- Exit state ----------
if st.session_state.exited:
    st.info("Exiting the application... press 'Clear board' to start again.")
    if st.button("🧺 Clear board"):
        st.session_state.memory = [SystemMessage(content=M["prompt"])]
        st.session_state.exited = False
        st.rerun()
    st.stop()


# ---------- Starter pins / clear button ----------
if len(st.session_state.memory) == 1:
    cols = st.columns(3)
    for col, text in zip(cols, M["starters"]):
        if col.button(text, key=f"starter_{text}"):
            st.session_state.pending = text
            st.rerun()
    st.markdown('<div class="hint">pin a thought, or type below (0 to exit)</div>', unsafe_allow_html=True)
else:
    if st.button("🧺 Clear board"):
        st.session_state.memory = [SystemMessage(content=M["prompt"])]
        st.rerun()


# ---------- Chat input ----------
typed = st.chat_input("Say something...")
prompt = st.session_state.pending or typed
st.session_state.pending = None

if prompt:
    if prompt.strip() == "0":
        st.session_state.exited = True
        st.rerun()

    st.session_state.memory.append(HumanMessage(content=prompt))
    pin("user", prompt)

    # Send the whole memory so the bot remembers previous content
    with st.spinner("thinking..."):
        response = model.invoke(st.session_state.memory)
    st.session_state.memory.append(AIMessage(content=response.content))
    pin("bot", response.content)
