# Knowvia - KTU study resources and activity points (Streamlit UI)
# Install:  pip install streamlit
# Run:      streamlit run knowvia_app.py
import re
import streamlit as st

st.set_page_config(page_title="Knowvia", page_icon="📚", layout="centered")

# ---------------------------------------------------------------- data
EV = ["Bulb and Beaker", "KTU ECE Classroom", "Shastra Technical Institute", "Sreenath Vadassery"]
EB = ["Basic Electrical and Electronics Engineering – Pearson", "A Course in Electrical Technology – J.B. Gupta",
      "Introduction to Electrical Engineering – Premlet & Imthias",
      "Electrical Engineering: Principles and Applications – Hambley"]
NV = ["Gautam Varde", "Shastra Technical Institute", "Engineering Funda", "Bulb and Breaker"]
EGV = ["Engineering Graphics by Nithin", "Franklin’s Lectures – Engineering", "Manas Patnaik", "Mechanical Engineering Classroom"]
EGB = ["Engineering Graphics for Degree – John", "Engineering Graphics – K. C. John", "Engineering Graphics – Varghese",
       "Engineering Drawing and Graphics – K. Venugopal"]
PV = ["Tech Talkz", "IMP Learn", "Franklin’s Lectures – Engineering"]
PB = ["Introduction to Computation and Programming Using Python – Guttag", "Fundamentals of Python – Lambert, Juneja",
      "Exploring Python – Budd"]
PHY_B = ["Physics for Engineers – Verma", "Lectures on Physics – Feynman", "Engineering Physics – B.K. Panday",
         "Engineering Physics – Josh"]
L9R, L44L = "Technical library 9R, Ground floor", "Technical library 44L, First floor"


def T(n, kw, v, b, l=None):
    return dict(n=n, kw=kw, v=v, b=b, l=l)


SUBJ = [
    dict(n="Physics", kw=["physics", "optics", "laser", "semiconductor"], t=[
        T("Optics", ["optics"], ["Learn with Thasni", "Sajeev Mohan 4 U", "Learnino Btech"],
          ["Introduction to Optics and Laser in Engineering – Laufer", "Modern Optical Engineering – Smith",
           "Photonics – Optical Electronics in Modern Communication"], L9R),
        T("Laser", ["laser"], ["Lokesh Physics Academy", "Sajeev Mohan 4 U", "Learnino Btech", "Physics Jessy"],
          ["Laser Electronics – Verdeyen", "Laser Fundamentals – Silfvast",
           "Industrial Lasers and Their Applications – Luxon & Parker", "Lasers and Non-Linear Optics – Laud"], L9R),
        T("Semiconductor physics", ["semiconductor physics"],
          ["Learnino Btech", "Engineering Physics by Sanjiv", "Shastra Technical Institute", "Physics Jessy"], PHY_B, L44L),
        T("Semiconductor devices", ["semiconductor device"],
          ["Engineering Physics by Sanjiv", "Shastra Technical Institute", "Learnino Btech", "Physics Jessy"], PHY_B, L44L),
    ]),
    dict(n="Mathematics", kw=["math", "linear algebra", "differential", "laplace"], t=[
        T("Linear algebra", ["linear algebra"],
          ["RVS Maths Academy", "Sarath’s Maths Class Room", "Pradeep Giri Academy", "Btech Mathematics"],
          ["Engineering Mathematics Volume 2 – Babu Ram", "Mathematical Techniques – D.W. Jordan & P. Smith",
           "Advanced Engineering Mathematics – Kreyszig", "Advanced Modern Engineering Mathematics – Glyn James"]),
        T("Differential equations", ["differential"],
          ["Pradeep Giri Academy", "RVS Maths Academy", "Btech Mathematics", "Sarath’s Maths Class Room"],
          ["Elementary Differential Equations and Boundary Value Problems – Boyce & DiPrima",
           "Differential Equations – Ross", "Differential Equations and Their Applications – Zafar Ahsan",
           "Differential Equations – Ayres"]),
        T("Laplace transforms", ["laplace"],
          ["Learn with Josy Vaidyan", "RVS Maths Academy", "Btech Mathematics", "Girish Physics"],
          ["The Laplace Transforms – Schiff", "Engineering Mathematics – Koneru Sarveswara Rao",
           "Advanced Engineering Mathematics – R.K. Jain & S.R.K. Iyengar",
           "Advanced Engineering Mathematics – Dr. A.B. Mathur & V.P. Jaggi"]),
    ]),
    dict(n="Engineering Graphics", kw=["engineering graphics", "graphics"],
         t=[T(f"Module {i}", [f"module {i}"], EGV, EGB) for i in range(1, 5)]),
    dict(n="Algorithmic Thinking with Python", kw=["atp", "algorithm", "programming", "python"], t=[
        T("Module 1", ["module 1"], PV, PB), 
        T("Module 2", ["module 2"], PV + ["Bhushara Abdulrahim"],
          ["Introduction to Algorithms – Cormen, Leiserson", "Algorithms – Sedgewick, Wayne",
           "Design and Analysis of Algorithms – V. V. Muniswar", "Fundamentals of Python – Lambert, Juneja"]),
        T("Module 3", ["module 3"], PV, PB), T("Module 4", ["module 4"], PV, PB),
    ]),
    dict(n="Basic Electrical & Electronics", kw=["bee", "electrical", "electronic"], t=[
        T("DC electric circuits", ["dc circuit", "dc electric", "elementary"], EV, EB),
        T("AC fundamentals", ["ac fundamental"], EV, EB),
        T("Introduction to electronic devices", ["introduction to electronic"], NV,
          ["Basic Electronics – Pearson", "Electronics Fundamentals and Applications – D. Chattopadhyay & P.C. Rakshit",
           "Principles of Electronic Materials and Devices", "Foundations of Electronics – Pearson"]),
        T("Modern electronics and applications", ["modern electronics"], NV,
          ["Electronics Fundamentals and Applications – D. Chattopadhyay & P.C. Rakshit",
           "Electronics in Industry – Chute Chute", "Principles of Electronic Materials and Devices"]),
    ]),
]

CATS = {"S": "Sports, arts & more", "N": "Service, NSS & NCC", "T": "Events & presentations",
        "C": "Clubs & student roles", "I": "Innovation & research", "X": "Certifications & training"}

# (category, title, keywords, points rows split by "; ", evidence, maximum)
A = [
    ("S", "Sports, arts & games", "sports|arts|games|sport|game", "",
     "Certificates from the hosting college, University, Dean (Student Affairs), College Union Advisor, staff-in-charge of the event or recognised professional bodies.", ""),
    ("S", "College magazine writing", "article|essay|poem|technical notes|magazine|college magazine", "5 per magazine",
     "Copy of the publication or certificate from the Editorial Committee.", "5 per magazine in an academic year"),
    ("S", "Four-wheeler driving licence", "licence|license|driving", "5",
     "Copy of the licence showing issue date, obtained during the original programme duration.", "5"),
    ("N", "Community service & volunteering", "community|volunteer|service", "Two days: 5; Up to one week: 10",
     "Certificate from the NSS Programme Officer, Faculty Coordinator, or Government, local body or NGO officials. Pandemic, disaster and relief volunteering counts.", "10"),
    ("N", "Blood donation", "blood|donat", "5 per donation",
     "Certificate from a Government, Medical College or District Hospital blood bank, or a hospital licensed by the State Blood Transfusion Council.", "10"),
    ("N", "THRIVE project", "thrive", "10 per semester",
     "Participation in the Tribal Higher Education and Interactive Venture for Excellence (THRIVE) project for at least 5 days in a semester.", "20"),
    ("N", "Tree planting", "tree|planting|sapling", "5", "Tree geo-tagging certificate from the University NSS Cell.", "5"),
    ("N", "NSS volunteership", "nss volunteer|nss", "30",
     "Two years of volunteership completed per the NSS Manual. Certificate from the University NSS Cell.", "30"),
    ("N", "NSS leadership camp (University level)", "nss leadership", "20",
     "100-hour camp. Certificate from the University NSS Cell.", "20"),
    ("N", "State NSS festival & meet winners", "nss festival|nss meet", "15 (first or second position)",
     "Competition organised by the State Government or State NSS Cell.", "15"),
    ("N", "Special service certificate", "special service", "15",
     "Issued by the State Government, State NSS Cell or NCC Directorate for exceptional NSS/NCC activities.", "15"),
    ("N", "State or national NSS/NCC awards", "nss award|ncc award", "State award: 15; National award: 25",
     "Documentary proof of the award.", "40"),
    ("N", "Approved national camps (NIC, NYF, Pre-RDC)", "nss camp|nic|nyf|pre-rdc", "15",
     "Certificate from the University/State NSS Cell or NCC Directorate.", "15"),
    ("N", "Ten-day volunteer service", "volunteer service|ten-day", "15",
     "At least 10 days (50 hours) in an official State programme or special project of the State Government or NSS/NCC Directorate.", "15"),
    ("N", "RDC, IDC & international NSS/NCC events", "republic day|rdc|idc", "25",
     "Participation in Republic Day Camp, Independence Day Camp or approved international events, certified by the State Cell/Directorate.", "25"),
    ("N", "NCC certificates", "ncc", "B Certificate: 20; C Certificate: 30; One year with minimum parade attendance: 10",
     "Certificate from the University / NCC Directorate.", "30"),
    ("N", "First aid, CPR & fire safety training", "first aid|cpr|fire safety|fire and safety", "5 per programme",
     "At least a half-day certified training by Government bodies, approved agencies, Fire and Rescue Services or registered hospitals.", ""),
    ("N", "Basic swimming proficiency", "swimming", "5",
     "Certificate from Panchayat/Municipality instructors, Kerala State Sports Council coaches, registered academies or the Physical Education Department after a formal test.", "5"),
    ("T", "Tech-fest participation", "tech fest|techfest|technical fest",
     "College: 2; Zonal: 5; State: 10; National: 20; International: 30", "Fest organised or approved by KTU.", ""),
    ("T", "Tech-fest winners", "tech fest winner|techfest winner",
     "College: 5; Zonal: 10; State: 20; National: 40; International: 40", "Fest organised or approved by KTU.", ""),
    ("T", "Professional society events: participation", "ieee|iet|asme|sae|professional society",
     "College: 2; Zonal: 5; State: 10; National: 15; International: 20",
     "Technical events by societies such as IEEE, IET, ASME and SAE.", ""),
    ("T", "Professional society events: winners", "professional society winner|ieee winner|iet winner",
     "College: 3; Zonal: 7; State: 15; National: 25; International: 35",
     "First, second or third place in events by societies such as IEEE, IET, ASME and SAE.", ""),
    ("T", "Conferences, seminars, webinars, workshops & STTPs", "conference|webinar|seminar|workshop|sttp", "5 per event",
     "Full-time events by IITs, IIITs, NITs, Central Universities, Institutions of National Importance or NIRF Top 100 institutes. Fest events are excluded.", "15"),
    ("T", "Poster presentation", "poster", "5 per event",
     "Event organised/approved by KTU or held by IITs, IIITs, NITs, Central Universities, national-importance institutions or NIRF Top 100 institutes.", ""),
    ("T", "Paper presentation: participation", "paper presentation|paper", "10 per event",
     "Event organised by KTU or held by IITs, IIITs, NITs, Central Universities, national-importance institutions or NIRF Top 100 institutes.", ""),
    ("T", "Paper presentation: winners", "paper presentation winner|paper winner", "First prize: 20; Second or third: 15",
     "Event organised/approved by KTU or held by recognised institutions (as above).", "40"),
    ("T", "Paper presentation at KTU-affiliated institutions", "ktu affiliated paper|ktu paper",
     "Participation: 5 per event; First prize: 10; Second or third: 7", "Event at a KTU-affiliated institution.", ""),
    ("T", "National hackathons", "national hackathon|hackathon", "First prize: 40; Second prize: 35; Third prize: 30",
     "Smart India Hackathon, KAVACH Cybersecurity Hackathon and hackathons by Central Government departments or missions. Certificate from the organiser.", "40"),
    ("T", "International hackathons", "international hackathon|hackathon",
     "First prize: 40; Second or third: 35; Participation: 30",
     "NASA Space Apps, Imagine Cup, Google Solution Challenge, Call for Code, Meta Global Hackathon, YESIST12, AWS hackathons, Hack Zurich, Junction. Certificate from the organiser.", "40"),
    ("C", "Student professional society membership", "membership|professional membership",
     "Member: 5; Executive Committee: 10; Secretary, Chapter Lead or Chair: 15; Event coordinator: 5 per event",
     "At least 2 academic years of membership. Examples: IEEE, IET, ASME, SAE, ACM, ASCE, ISA.", "15"),
    ("C", "College union", "college union|union",
     "College office bearer: 20; College executive member: 15; University union office bearer: 30; University union member: 25; Coordinator: 5 per event",
     "Certificate from the College Union Advisor.", "30"),
    ("C", "Department student association", "department association|association",
     "Executive member or office bearer: 5 per year; Coordinator: 5 per event", "Certificate from the HOD.", "10"),
    ("C", "Class representative", "class representative|class rep|cr", "5 per academic year",
     "One representative per class. Certificate from the SFA.", "10"),
    ("C", "Industrial visit coordinator", "industrial visit coordinator|iv coordinator|iv", "5",
     "Visit of at least 6 days. Up to 2 coordinators per class.", "5"),
    ("C", "Placement cell", "placement", "Executive member: 5; Coordinator or convenor: 10",
     "At least one academic year. Up to 2 coordinators, at least one a female student. Certificate from the CGPU Staff-in-Charge.", "10"),
    ("C", "IEDC cell", "iedc", "Executive member or office bearer: 5 per year; Coordinator: 5 per event",
     "At least one academic year. Certificate from the IEDC Staff-in-Charge.", "10"),
    ("C", "College magazine editorial board", "editorial", "5",
     "Certificate from the Editorial Committee staff or College Union Advisor. Given to at most 8 students a year (not the Magazine Editor).", "10"),
    ("C", "Hobby clubs", "hobby|club", "5 per academic year (executive member or convenor)",
     "Photography, film, music, dance, literary, debate, coding, nature clubs and similar. Certificate from the club staff-in-charge and College Union Advisor.", "10"),
    ("C", "Best mini project, project or seminar", "best project|best seminar|best mini", "5",
     "One student per class (minimum strength 30). Certificate from the Evaluation Committee Coordinator and SFA, approved by the HoD.", ""),
    ("X", "ICFOSS & FOSS club", "foss|icfoss",
     "FOSS Club member (2+ activities): 5; Lead, coordinator or ambassador: 10; ICFOSS workshop or bootcamp (2+ days): 5; FOSS hackathon or event: 5; Validated open-source contribution: 10; ICFOSS project or internship (15+ days): 10",
     "Club period of at least one academic year. Certificates from ICFOSS, approved organisers or the FOSS Club faculty-in-charge.", "20"),
    ("X", "Short-term internship", "short term internship|internship", "10",
     "At least 2 weeks or 10 working days. Certificate from the organisation.", "10"),
    ("X", "Long-term internship", "long term internship", "15",
     "At least 3.5 months per KTU guidelines. Certificate must show start and end dates.", "15"),
    ("X", "English proficiency tests", "english|toefl|ielts|pte|bec|proficiency",
     "TOEFL iBT: 105+ = 30, 95–104 = 25, 80–94 = 20; IELTS: 7.5+ = 30, 7.0 = 25, 6.5 = 20; PTE: 76+ = 30, 65–75 = 25, 58–64 = 20; Cambridge BEC: C1 = 25, B2 = 20, B1 = 15",
     "Official score report taken during the original programme duration.", "30"),
    ("X", "Aptitude tests (GRE, GATE, CAT, GMAT)", "aptitude|gre|gate|cat|gmat",
     "GRE: 320+ = 30, 310–319 = 25, 300–309 = 20; GATE: AIR ≤5000 = 30, ≤15000 = 25, qualified = 20; CAT: 95%ile+ = 30, 90–94 = 25, 85–89 = 20; GMAT: 700+ = 30, 650–699 = 25, 600–649 = 20",
     "Official scorecard with score, percentile, date and candidate details.", "30"),
    ("X", "Industrial visit report (S5 or S6)", "industrial visit report|iv report", "5",
     "Visit at least four relevant industries. Report with observations, processes, learning outcomes and photos, certified by faculty and the SFA.", "5"),
    ("X", "Approved skilling courses (NPTEL, SWAYAM)", "skilling|nptel|swayam|skill course|spoken tutorial|course",
     "1 per course hour",
     "Only University-approved courses count. Certificate from the platform; the SFA checks the approved list. Unapproved courses earn nothing.", "40"),
    ("X", "LEAP – IIT Madras skill bootcamps", "leap",
     "Bootcamps LPB01 and LPB02: 10; Courses LP1XX/LP2XX/LP3XX: 15 per course; Mentor-assigned project or prototype: 20",
     "LEAP certificate from IIT Madras Incubation Cell or partners, or a completion letter from the LEAP mentor.", "30"),
    ("X", "GDC AI Workforce Internship", "gdc|ai workforce",
     "AI Grading Test: 5; Learning Track: 15; Fellowship Track coursework: 25; 6-month internship (GDC Fellow): 35",
     "Certificate from AICTE, the programme executor or National Health Mission.", "35"),
    ("I", "Young Innovators Programme (K-DISC)", "yip",
     "Group II coordinator: 5; Group III idea accepted: 5; Shortlisted for district round: 10; District winner or finalist: 20; State winner: 35",
     "Certificate from K-DISC or authorised YIP officials. Group II needs at least one academic year.", "35"),
    ("I", "STRIDE (K-DISC)", "stride",
     "Volunteer (1 year): 5; Member: 5; Leadership team: 10; High-impact project team: 10 to 20; Phase 1 idea accepted: 5; Phase 2 selected: 10; Phase 3 selected: 20; State winner: 35",
     "Certificate from K-DISC or authorised STRIDE officials.", "35"),
    ("I", "ICFOSS-certified FOSS solution", "icfoss solution|foss solution", "25",
     "A working FOSS-based solution or innovation certified by ICFOSS.", "25"),
    ("I", "Registered start-up", "startup|start-up|start up", "30",
     "Registered under MSME, DPIIT, ROC, Kerala Startup Mission or another recognised Government body.", "30"),
    ("I", "Patent & intellectual property", "patent|intellectual property|ipr",
     "Filed with IPO/WIPO: 20; Published in Patent Journal: 30; Granted: 40; Licensed to industry: 40",
     "Documentary evidence from the competent authority.", "40"),
    ("I", "Prototype development and testing", "prototype", "40",
     "Working hardware or software model, tested and validated by the Innovation Cell or an approved Government agency. Submit the validation certificate.", "40"),
    ("I", "Venture capital or angel funding", "venture|angel|funding|capital", "40",
     "Funding agreement, sanction letter or investment confirmation for a student-developed product or idea.", "40"),
    ("I", "Societal innovation", "societal|innovation", "40",
     "Student solution for community needs, implemented through IEDC, local bodies or approved agencies, with a validation letter confirming measurable social impact.", "40"),
    ("I", "Research publication", "research|journal|publication", "SCI/SCIE/Scopus Q1–Q2: 40; Q3–Q4: 25",
     "Paper copy or acceptance letter from the Editorial Office.", "40"),
]

SPORTS = {"Participation": [1, 5, 10, 20, 40], "Winner": [5, 10, 20, 40, 40], "Team": [3, 5, 15, 30, 40]}
LEVELS = ["College", "Zonal", "State", "National", "International"]


# ---------------------------------------------------------------- logic
def hit(q, k):
    """Short keywords (cr, iv, cat, gre...) must match as whole words."""
    if len(k) <= 3:
        return re.search(r"\b" + re.escape(k) + r"\b", q) is not None
    return k in q


def bot(kind="text", text="", chips=None, **data):
    return dict(role="bot", kind=kind, text=text, chips=chips or [], **data)


def welcome():
    return bot(text="**What are you studying or chasing points for?**\n\nBooks and video channels for first-year subjects, "
                    "and KTU activity-point rules with the evidence you need. Ask in your own words or pick below.",
               chips=[("Study resources", ("subjects",)), ("Activity points", ("cats",))])


def run(action):
    """Turn a button action into bot messages."""
    kind = action[0]
    if kind == "subjects":
        return [bot(text="Pick a subject.", chips=[(s["n"], ("topics", i)) for i, s in enumerate(SUBJ)])]
    if kind == "topics":
        s = SUBJ[action[1]]
        return [bot(text=f"**{s['n']}** – choose a topic.",
                    chips=[(t["n"], ("res", action[1], j)) for j, t in enumerate(s["t"])])]
    if kind == "res":
        si, ti = action[1], action[2]
        others = [(f"Also: {t['n']}", ("res", si, j)) for j, t in enumerate(SUBJ[si]["t"]) if j != ti]
        return [bot("res", s=si, t=ti, chips=others)]
    if kind == "cats":
        return [bot(text="Which area does the activity fall under?", chips=[(v, ("list", k)) for k, v in CATS.items()])]
    if kind == "list":
        return [bot(text=f"**{CATS[action[1]]}** – pick an activity.",
                    chips=[(a[1], ("act", i)) for i, a in enumerate(A) if a[0] == action[1]])]
    if kind == "act":
        rel = action[2] if len(action) > 2 else []
        return [bot("sports" if action[1] == 0 else "act", i=action[1],
                    chips=[(f"Related: {A[r][1]}", ("act", r)) for r in rel])]
    return []


def ask(raw):
    q = raw.lower().strip()
    if re.match(r"^(bye|goodbye|exit|quit|stop)\b", q):
        return [bot(text="Thanks for using Knowvia. Keep learning, and good luck!")]
    greet = r"^(hi+|hello+|hey+|helo+|hai|yo|howdy|sup|wassup|good (morning|afternoon|evening)|morning|evening|how are you|hey there|hello there|hi there)\W*$"
    if re.match(greet, q):
        return [bot(text="Hello! I can find study material or KTU activity points. What do you need?",
                    chips=[("Study resources", ("subjects",)), ("Activity points", ("cats",))])]
    if re.match(r"^(academics?|study|resources?|subjects?)$", q):
        return run(("subjects",))
    if re.match(r"^(activity|activities|points|activity points)$", q):
        return run(("cats",))

    for si, s in enumerate(SUBJ):
        keys = s["kw"] + [k for t in s["t"] for k in t["kw"] if not k.startswith("module")]
        if any(hit(q, k) for k in keys) or (s["n"] == "Engineering Graphics" and hit(q, "eg")):
            ti = next((j for j, t in enumerate(s["t"]) if any(hit(q, k) for k in t["kw"])), None)
            if ti is None and s["n"] != "Mathematics":
                d = re.search(r"\d", q)
                if d:
                    ti = next((j for j, t in enumerate(s["t"]) if t["n"] == f"Module {d.group()}"), None)
            return run(("res", si, ti)) if ti is not None else run(("topics", si))

    scored = []
    for i, a in enumerate(A):
        score = sum(len(k) for k in a[2].split("|") if hit(q, k))
        if score:
            scored.append((score, i))
    scored.sort(key=lambda x: -x[0])
    if scored:
        return run(("act", scored[0][1], [i for _, i in scored[1:4]]))
    return [bot(text="I couldn’t find that. Try a keyword like “NSS”, “internship” or “optics books”, or browse below.",
                chips=[("Study resources", ("subjects",)), ("Activity points", ("cats",))])]


def go(label, action):
    st.session_state.msgs.append(dict(role="user", text=label))
    st.session_state.msgs.extend(run(action))


# ---------------------------------------------------------------- rendering
st.markdown("""
<style>
.block-container{padding-top:2rem}
h1{letter-spacing:-.02em}
div[data-testid="stButton"] button{border-radius:999px;padding:.25rem 1rem}
.pts{background:#FFF3D1;color:#5E4100;border-radius:14px;padding:12px 16px;margin:6px 0}
.pts .r{display:flex;justify-content:space-between;gap:12px;padding:2px 0}
.pts .r b{font-size:1.15rem;white-space:nowrap}
.pts .big{font-size:2rem;font-weight:700}
.pts .mx{font-size:.85rem;opacity:.85;margin-top:4px}
</style>""", unsafe_allow_html=True)

if "msgs" not in st.session_state:
    st.session_state.msgs = [welcome()]
msgs = st.session_state.msgs

with st.sidebar:
    st.markdown("## 📚 Knowvia")
    st.caption("Study resources")
    for i, s in enumerate(SUBJ):
        st.button(s["n"], key=f"ns{i}", on_click=go, args=(s["n"], ("topics", i)), use_container_width=True)
    st.caption("Activity points")
    for k, v in CATS.items():
        st.button(v, key=f"na{k}", on_click=go, args=(v, ("list", k)), use_container_width=True)
    st.button("Start over", key="reset", on_click=lambda: st.session_state.update(msgs=[welcome()]), use_container_width=True)

prompt = st.chat_input("Try “blood donation” or “physics books”")
if prompt:
    msgs.append(dict(role="user", text=prompt))
    msgs.extend(ask(prompt))


def draw(m, idx):
    if m["text"]:
        st.markdown(m["text"])
    if m["kind"] == "res":
        s, t = SUBJ[m["s"]], SUBJ[m["s"]]["t"][m["t"]]
        with st.container(border=True):
            st.subheader(t["n"])
            st.caption(s["n"])
            tv, tb = st.tabs(["Videos", "Books"])
            with tv:
                st.caption("YouTube channels")
                for x in t["v"]:
                    st.markdown(f"- {x}")
            with tb:
                for x in t["b"]:
                    st.markdown(f"- {x}")
                if t["l"]:
                    st.info(f"Find these in the {t['l']}.")
    elif m["kind"] == "act":
        a = A[m["i"]]
        rows = ""
        for r in a[3].split("; "):
            if ": " in r:
                lab, val = r.rsplit(": ", 1)
                rows += f"<div class='r'><span>{lab}</span><b>{val}</b></div>"
            else:
                mt = re.match(r"^(\d+)\s*(.*)$", r)
                rows += f"<div class='big'>{mt.group(1)} <small style='font-size:1rem;font-weight:500'>points {mt.group(2)}</small></div>" if mt else f"<div class='big'>{r}</div>"
        if a[5]:
            rows += f"<div class='mx'>Maximum: {a[5] + ' points' if a[5].isdigit() else a[5]}</div>"
        with st.container(border=True):
            st.subheader(a[1])
            st.caption(CATS[a[0]])
            st.markdown(f"<div class='pts'>{rows}</div>", unsafe_allow_html=True)
            st.markdown(f"**Evidence needed.** {a[4]}")
    elif m["kind"] == "sports":
        with st.container(border=True):
            st.subheader("Sports, arts & games")
            st.caption("Points depend on how you took part and how high the level was")
            kind = st.radio("How did you take part?", list(SPORTS), horizontal=True, key=f"sp{idx}")
            for lv, pts in zip(LEVELS, SPORTS[kind]):
                c1, c2, c3 = st.columns([2, 5, 1])
                c1.write(lv)
                c2.progress(pts / 40)
                c3.markdown(f"**{pts}**")
            st.markdown(f"**Evidence needed.** {A[0][4]}")


for idx, m in enumerate(msgs):
    with st.chat_message("user" if m["role"] == "user" else "assistant", avatar=None if m["role"] == "user" else "📚"):
        if m["role"] == "user":
            st.write(m["text"])
        else:
            draw(m, idx)

# Quick-reply chips belong to the latest bot message only
if msgs and msgs[-1]["role"] == "bot" and msgs[-1]["chips"]:
    chips = msgs[-1]["chips"]
    for row in range(0, len(chips), 3):
        cols = st.columns(3)
        for j, (label, action) in enumerate(chips[row:row + 3]):
            cols[j].button(label, key=f"chip{len(msgs)}_{row + j}", on_click=go, args=(label, action),
                           use_container_width=True)
