import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from sqlalchemy import create_engine, text

# ── Database ──────────────────────────────
@st.cache_resource
def get_engine():
    return create_engine("mysql+mysqlconnector://root:DibyaSQL%400911@localhost/food_wastage_db")

def run_query(q):
    with get_engine().connect() as conn:
        return pd.read_sql(text(q), conn)

def run_write(q, p={}):
    with get_engine().begin() as conn:
        conn.execute(text(q), p)

# ── Page Config ───────────────────────────
st.set_page_config(
    page_title="Food Wastage Management System",
    page_icon="🍱",
    layout="wide"
)

# ── Colors ────────────────────────────────
G      = "#4CAF50"
GD     = "#2E7D32"
GL     = "#81C784"
BG     = "#1C1C1C"
CARD   = "#1e1e1e"
TXT    = "#EEEEEE"
DIM    = "#9E9E9E"
COLORS = [G, GL, GD, "#A5D6A7", "#66BB6A", "#388E3C"]
CL     = dict(
    paper_bgcolor="#1e1e1e",
    plot_bgcolor="#1e1e1e",
    font=dict(color=TXT, size=13),
    legend=dict(font=dict(color=TXT)),
    margin=dict(l=20, r=20, t=40, b=20)
)

# ── Sidebar ───────────────────────────────
with st.sidebar:
    st.markdown(f"""
        <div style='text-align:center;padding:24px 0 14px;'>
            <div style='font-size:3rem;'>🍱</div>
            <div style='color:{G};font-size:1.2rem;font-weight:800;
                        margin-top:8px;letter-spacing:0.05em;'>
                Food Wastage MS
            </div>
            <div style='color:{DIM};font-size:0.75rem;margin-top:4px;'>
                Local Food Wastage Management
            </div>
        </div>
        <hr style='border:1px solid {G};margin:6px 0 18px;opacity:0.5;'>
    """, unsafe_allow_html=True)

    page = st.radio("📌 Navigate", [
        "🏠 Home",
        "📊 SQL Query Results",
        "🔍 Filter & Search",
        "✏️ CRUD Operations",
        "📈 EDA Visualizations"
    ])

    st.markdown(f"""
        <hr style='border:1px solid #2a2a2a;margin:20px 0 10px;'>
        <div style='text-align:center;color:{DIM};font-size:0.72rem;padding-bottom:10px;'>
            Built with Python & Streamlit<br>Powered by MySQL
        </div>
    """, unsafe_allow_html=True)

# ── Helper Components ─────────────────────

def glow_metric(label, value, icon, col):
    col.markdown(f"""
        <div style='
            background: linear-gradient(135deg, #1a2e1a 0%, #1e1e1e 100%);
            border: 1px solid {G};
            border-radius: 16px;
            padding: 24px 16px;
            text-align: center;
            box-shadow: 0 0 18px rgba(76,175,80,0.25), 0 4px 15px rgba(0,0,0,0.4);
            transition: all 0.3s ease;
        '>
            <div style='font-size:2rem;margin-bottom:8px;'>{icon}</div>
            <div style='color:{G};font-size:0.8rem;font-weight:700;
                        letter-spacing:0.08em;text-transform:uppercase;
                        margin-bottom:10px;'>{label}</div>
            <div style='color:#ffffff;font-size:2.2rem;font-weight:800;
                        text-shadow: 0 0 12px rgba(76,175,80,0.6);'>{value}</div>
        </div>
    """, unsafe_allow_html=True)

def glass_card(title, items, icon=""):
    items_html = "".join([
        f"<li style='margin-bottom:10px;color:{TXT};'>{i}</li>"
        for i in items
    ])
    st.markdown(f"""
        <div style='
            background: linear-gradient(135deg, #1a2e1a 0%, #1a1a1a 100%);
            border: 1px solid rgba(76,175,80,0.4);
            border-radius: 16px;
            padding: 24px 28px;
            box-shadow: 0 0 20px rgba(76,175,80,0.15), 0 4px 20px rgba(0,0,0,0.4);
            height: 100%;
        '>
            <div style='
                color:{G};font-size:1.05rem;font-weight:700;
                border-left:4px solid {G};padding-left:12px;
                margin-bottom:18px;letter-spacing:0.03em;
            '>{icon} {title}</div>
            <ul style='padding-left:18px;line-height:1.9;margin:0;'>
                {items_html}
            </ul>
        </div>
    """, unsafe_allow_html=True)

def page_header(title, subtitle):
    st.markdown(f"""
        <div style='margin-bottom:8px;'>
            <h1 style='color:{G};font-size:2rem;font-weight:800;
                       margin-bottom:4px;'>{title}</h1>
            <p style='color:{DIM};font-size:1rem;margin:0;'>{subtitle}</p>
        </div>
        <hr style='border:1px solid rgba(76,175,80,0.4);margin:14px 0 24px;'>
    """, unsafe_allow_html=True)

def sec(title):
    st.markdown(f"""
        <div style='
            border-left:4px solid {G};padding-left:12px;
            color:{G};font-size:1.05rem;font-weight:700;
            margin:24px 0 12px;letter-spacing:0.02em;
        '>{title}</div>
    """, unsafe_allow_html=True)

def hdiv():
    st.markdown(f"<hr style='border:1px solid #2a2a2a;margin:24px 0;'>",
                unsafe_allow_html=True)

def result_badge(n, label="records"):
    st.markdown(f"""
        <div style='
            display:inline-block;
            background:rgba(76,175,80,0.15);
            border:1px solid {G};
            border-radius:20px;
            padding:4px 16px;
            color:{G};
            font-weight:700;
            font-size:0.9rem;
            margin-bottom:14px;
        '>✅ {n} {label} returned</div>
    """, unsafe_allow_html=True)

def crud_card(content_fn):
    st.markdown(f"""
        <div style='
            background:linear-gradient(135deg,#1a2e1a 0%,#1a1a1a 100%);
            border:1px solid rgba(76,175,80,0.35);
            border-radius:16px;
            padding:28px;
            box-shadow:0 0 20px rgba(76,175,80,0.12),0 4px 20px rgba(0,0,0,0.4);
            margin-top:10px;
        '>
    """, unsafe_allow_html=True)
    content_fn()
    st.markdown("</div>", unsafe_allow_html=True)

# ════════════════════════════════════════
# HOME
# ════════════════════════════════════════
if page == "🏠 Home":
    page_header(
        "🍱 Local Food Wastage Management System",
        "Connecting surplus food providers to those in need — reducing waste, fighting hunger."
    )

    c1, c2, c3, c4 = st.columns(4)
    glow_metric("Total Providers", run_query("SELECT COUNT(*) AS n FROM providers")['n'][0], "🏪", c1)
    glow_metric("Total Receivers", run_query("SELECT COUNT(*) AS n FROM receivers")['n'][0], "🙋", c2)
    glow_metric("Food Listings",   run_query("SELECT COUNT(*) AS n FROM food_listings")['n'][0], "🍲", c3)
    glow_metric("Total Claims",    run_query("SELECT COUNT(*) AS n FROM claims")['n'][0], "📋", c4)

    st.markdown("<br>", unsafe_allow_html=True)
    ca, cb = st.columns(2)
    with ca:
        glass_card("About This System", [
            f"Restaurants can <b style='color:{G};'>list surplus food</b>",
            f"NGOs can <b style='color:{G};'>claim available food</b>",
            f"MySQL stores <b style='color:{G};'>food details & locations</b>",
            f"App enables <b style='color:{G};'>filtering, CRUD & visualization</b>"
        ], "🎯")
    with cb:
        glass_card("Impact & Goals", [
            f"Reduce <b style='color:{G};'>food wastage</b> in communities",
            f"Connect providers with <b style='color:{G};'>NGOs & individuals</b>",
            f"Enable <b style='color:{G};'>data-driven decisions</b>",
            f"Improve <b style='color:{G};'>food accessibility</b> across cities"
        ], "🌍")

# ════════════════════════════════════════
# SQL QUERY RESULTS
# ════════════════════════════════════════
elif page == "📊 SQL Query Results":
    page_header("📊 SQL Query Results",
                "Select any of the 15 SQL queries to view results.")

    queries = {
        "Q1 — Providers & Receivers per City":
            "SELECT p.City, COUNT(DISTINCT p.Provider_ID) AS Total_Providers, COUNT(DISTINCT r.Receiver_ID) AS Total_Receivers FROM providers p LEFT JOIN receivers r ON p.City = r.City GROUP BY p.City ORDER BY Total_Providers DESC",
        "Q2 — Provider Type Contributing Most Food":
            "SELECT p.Type, COUNT(p.Provider_ID) AS Total_Providers, SUM(fl.Quantity) AS Total_Food_Contributed FROM providers p JOIN food_listings fl ON p.Provider_ID = fl.Provider_ID GROUP BY p.Type ORDER BY Total_Food_Contributed DESC",
        "Q3 — Contact Info of Providers by City":
            "SELECT Name, Type, Address, City, Contact FROM providers ORDER BY City",
        "Q4 — Receivers with Most Claims":
            "SELECT r.Name, r.Type, r.City, COUNT(c.Claim_ID) AS Total_Claims FROM receivers r JOIN claims c ON r.Receiver_ID = c.Receiver_ID GROUP BY r.Receiver_ID, r.Name, r.Type, r.City ORDER BY Total_Claims DESC LIMIT 10",
        "Q5 — Total Food Quantity Available":
            "SELECT SUM(Quantity) AS Total_Food_Available, COUNT(Food_ID) AS Total_Listings FROM food_listings",
        "Q6 — City with Highest Food Listings":
            "SELECT Location AS City, COUNT(Food_ID) AS Total_Listings, SUM(Quantity) AS Total_Quantity FROM food_listings GROUP BY Location ORDER BY Total_Listings DESC LIMIT 10",
        "Q7 — Most Common Food Types":
            "SELECT Food_Type, COUNT(Food_ID) AS Total_Listings, SUM(Quantity) AS Total_Quantity FROM food_listings GROUP BY Food_Type ORDER BY Total_Listings DESC",
        "Q8 — Claims per Food Item":
            "SELECT fl.Food_Name, fl.Food_Type, COUNT(c.Claim_ID) AS Total_Claims FROM food_listings fl JOIN claims c ON fl.Food_ID = c.Food_ID GROUP BY fl.Food_ID, fl.Food_Name, fl.Food_Type ORDER BY Total_Claims DESC LIMIT 10",
        "Q9 — Provider with Most Successful Claims":
            "SELECT p.Name, p.Type, p.City, COUNT(c.Claim_ID) AS Successful_Claims FROM providers p JOIN food_listings fl ON p.Provider_ID = fl.Provider_ID JOIN claims c ON fl.Food_ID = c.Food_ID WHERE c.Status = 'Completed' GROUP BY p.Provider_ID, p.Name, p.Type, p.City ORDER BY Successful_Claims DESC LIMIT 10",
        "Q10 — Claim Status Percentage":
            "SELECT Status, COUNT(Claim_ID) AS Total_Claims, ROUND(COUNT(Claim_ID)*100.0/(SELECT COUNT(*) FROM claims),2) AS Percentage FROM claims GROUP BY Status ORDER BY Total_Claims DESC",
        "Q11 — Avg Quantity per Receiver":
            "SELECT ROUND(AVG(fl.Quantity),2) AS Avg_Quantity_Per_Receiver FROM claims c JOIN food_listings fl ON c.Food_ID = fl.Food_ID",
        "Q12 — Most Claimed Meal Type":
            "SELECT fl.Meal_Type, COUNT(c.Claim_ID) AS Total_Claims FROM food_listings fl JOIN claims c ON fl.Food_ID = c.Food_ID GROUP BY fl.Meal_Type ORDER BY Total_Claims DESC",
        "Q13 — Total Food Donated per Provider":
            "SELECT p.Name, p.Type, p.City, SUM(fl.Quantity) AS Total_Quantity_Donated FROM providers p JOIN food_listings fl ON p.Provider_ID = fl.Provider_ID GROUP BY p.Provider_ID, p.Name, p.Type, p.City ORDER BY Total_Quantity_Donated DESC LIMIT 10",
        "Q14 — Top Claimed Food Items with Expiry":
            "SELECT fl.Food_Name, fl.Food_Type, fl.Meal_Type, fl.Expiry_Date, COUNT(c.Claim_ID) AS Total_Claims FROM food_listings fl JOIN claims c ON fl.Food_ID = c.Food_ID GROUP BY fl.Food_ID, fl.Food_Name, fl.Food_Type, fl.Meal_Type, fl.Expiry_Date ORDER BY Total_Claims DESC LIMIT 10",
        "Q15 — City with Most Successful Claims":
            "SELECT p.City, COUNT(c.Claim_ID) AS Successful_Claims FROM providers p JOIN food_listings fl ON p.Provider_ID = fl.Provider_ID JOIN claims c ON fl.Food_ID = c.Food_ID WHERE c.Status = 'Completed' GROUP BY p.City ORDER BY Successful_Claims DESC LIMIT 10"
    }

    sel = st.selectbox("🔎 Select a Query", list(queries.keys()))
    df  = run_query(queries[sel])
    result_badge(len(df))
    st.dataframe(df, width="stretch")

# ════════════════════════════════════════
# FILTER & SEARCH
# ════════════════════════════════════════
elif page == "🔍 Filter & Search":
    page_header("🔍 Filter & Search",
                "Filter food listings by city, provider, food type and meal type.")

    cities = ["All"] + run_query("SELECT DISTINCT City FROM providers ORDER BY City")['City'].tolist()
    ptypes = ["All"] + run_query("SELECT DISTINCT Type FROM providers ORDER BY Type")['Type'].tolist()
    ftypes = ["All"] + run_query("SELECT DISTINCT Food_Type FROM food_listings ORDER BY Food_Type")['Food_Type'].tolist()
    mtypes = ["All"] + run_query("SELECT DISTINCT Meal_Type FROM food_listings ORDER BY Meal_Type")['Meal_Type'].tolist()

    c1, c2 = st.columns(2)
    with c1:
        s_city  = st.selectbox("📍 City",          cities)
        s_ftype = st.selectbox("🥗 Food Type",     ftypes)
    with c2:
        s_ptype = st.selectbox("🏪 Provider Type", ptypes)
        s_mtype = st.selectbox("🍽️ Meal Type",    mtypes)

    w = "WHERE 1=1"
    if s_city  != "All": w += f" AND fl.Location = '{s_city}'"
    if s_ftype != "All": w += f" AND fl.Food_Type = '{s_ftype}'"
    if s_ptype != "All": w += f" AND p.Type = '{s_ptype}'"
    if s_mtype != "All": w += f" AND fl.Meal_Type = '{s_mtype}'"

    df = run_query(f"""
        SELECT fl.Food_ID, fl.Food_Name, fl.Quantity, fl.Expiry_Date,
               fl.Food_Type, fl.Meal_Type, fl.Location,
               p.Name AS Provider_Name, p.Type AS Provider_Type,
               p.Contact AS Provider_Contact, p.Address
        FROM food_listings fl
        JOIN providers p ON fl.Provider_ID = p.Provider_ID {w}
    """)

    result_badge(len(df), "records found")
    st.dataframe(df, width="stretch")

    hdiv()
    sec("📞 Provider Contact Details")
    cq = "SELECT Name, Type, City, Contact, Address FROM providers WHERE 1=1"
    if s_city  != "All": cq += f" AND City = '{s_city}'"
    if s_ptype != "All": cq += f" AND Type = '{s_ptype}'"
    st.dataframe(run_query(cq), width="stretch")

# ════════════════════════════════════════
# CRUD OPERATIONS
# ════════════════════════════════════════
elif page == "✏️ CRUD Operations":
    page_header("✏️ CRUD Operations",
                "Add, update or delete food listings from the database.")

    op = st.radio("⚙️ Select Operation", [
        "➕ Add Food Listing",
        "✏️ Update Food Listing",
        "🗑️ Delete Food Listing"
    ])
    hdiv()

    if op == "➕ Add Food Listing":
        sec("➕ Add New Food Listing")
        c1, c2 = st.columns(2)
        with c1:
            fn  = st.text_input("🍱 Food Name")
            qty = st.number_input("📦 Quantity", min_value=1, value=10)
            exp = st.date_input("📅 Expiry Date")
            pid = st.number_input("🆔 Provider ID", min_value=1, value=1)
        with c2:
            pt  = st.selectbox("🏪 Provider Type", ["Restaurant","Grocery Store","Supermarket","Catering Service"])
            loc = st.text_input("📍 Location (City)")
            ft  = st.selectbox("🥗 Food Type", ["Vegetarian","Non-Vegetarian","Vegan"])
            mt  = st.selectbox("🍽️ Meal Type", ["Breakfast","Lunch","Dinner","Snacks"])
        if st.button("➕ Add Listing"):
            run_write(
                "INSERT INTO food_listings (Food_Name,Quantity,Expiry_Date,Provider_ID,Provider_Type,Location,Food_Type,Meal_Type) VALUES (:a,:b,:c,:d,:e,:f,:g,:h)",
                {"a":fn,"b":int(qty),"c":str(exp),"d":int(pid),"e":pt,"f":loc,"g":ft,"h":mt}
            )
            st.success("✅ Food listing added successfully!")
            st.rerun()

    elif op == "✏️ Update Food Listing":
        sec("✏️ Update Food Listing")
        fid = st.number_input("🆔 Food ID to Update", min_value=1, value=1)
        ex  = run_query(f"SELECT * FROM food_listings WHERE Food_ID={int(fid)}")
        if not ex.empty:
            st.dataframe(ex, width="stretch")
            c1, c2 = st.columns(2)
            with c1: nq = st.number_input("📦 New Quantity", min_value=1, value=10)
            with c2: ne = st.date_input("📅 New Expiry Date")
            if st.button("✏️ Update Listing"):
                run_write("UPDATE food_listings SET Quantity=:q,Expiry_Date=:e WHERE Food_ID=:id",
                          {"q":int(nq),"e":str(ne),"id":int(fid)})
                st.success("✅ Updated successfully!")
                st.rerun()
        else:
            st.warning("⚠️ No record found with that ID.")

    elif op == "🗑️ Delete Food Listing":
        sec("🗑️ Delete Food Listing")
        fid = st.number_input("🆔 Food ID to Delete", min_value=1, value=1)
        ex  = run_query(f"SELECT * FROM food_listings WHERE Food_ID={int(fid)}")
        if not ex.empty:
            st.dataframe(ex, width="stretch")
            if st.button("🗑️ Delete Listing"):
                run_write("DELETE FROM claims WHERE Food_ID=:id",        {"id":int(fid)})
                run_write("DELETE FROM food_listings WHERE Food_ID=:id", {"id":int(fid)})
                st.success("✅ Deleted successfully!")
                st.rerun()
        else:
            st.warning("⚠️ No record found with that ID.")

# ════════════════════════════════════════
# EDA VISUALIZATIONS
# ════════════════════════════════════════
elif page == "📈 EDA Visualizations":
    page_header("📈 EDA Visualizations",
                "Interactive charts and insights from the food wastage data.")

    sec("1️⃣ Food Type Distribution")
    df1  = run_query("SELECT Food_Type, COUNT(*) AS Count FROM food_listings GROUP BY Food_Type")
    fig1 = px.pie(df1, names="Food_Type", values="Count", hole=0.5,
                  color_discrete_sequence=COLORS)
    fig1.update_traces(textfont_color="white")
    fig1.update_layout(**CL)
    st.plotly_chart(fig1, use_container_width=True)
    hdiv()

    sec("2️⃣ Meal Type Claim Distribution")
    df2  = run_query("SELECT fl.Meal_Type, COUNT(c.Claim_ID) AS Total_Claims FROM food_listings fl JOIN claims c ON fl.Food_ID=c.Food_ID GROUP BY fl.Meal_Type ORDER BY Total_Claims DESC")
    fig2 = px.bar(df2, x="Total_Claims", y="Meal_Type", orientation="h",
                  color="Meal_Type", color_discrete_sequence=COLORS)
    fig2.update_layout(**CL, showlegend=False)
    st.plotly_chart(fig2, use_container_width=True)
    hdiv()

    sec("3️⃣ Claim Status Distribution")
    df3  = run_query("SELECT Status, COUNT(*) AS Count FROM claims GROUP BY Status")
    fig3 = px.pie(df3, names="Status", values="Count", hole=0.5,
                  color_discrete_sequence=[G, "#FF7043", "#FFA726"])
    fig3.update_traces(textfont_color="white")
    fig3.update_layout(**CL)
    st.plotly_chart(fig3, use_container_width=True)
    hdiv()

    sec("4️⃣ Top 10 Cities by Food Listings")
    df4  = run_query("SELECT Location AS City, COUNT(*) AS Total_Listings FROM food_listings GROUP BY Location ORDER BY Total_Listings DESC LIMIT 10")
    fig4 = px.bar(df4, x="City", y="Total_Listings",
                  color="Total_Listings", color_continuous_scale="Greens")
    fig4.update_layout(**CL)
    st.plotly_chart(fig4, use_container_width=True)
    hdiv()

    sec("5️⃣ Provider Type vs Total Food Contributed")
    df5  = run_query("SELECT p.Type, SUM(fl.Quantity) AS Total_Quantity FROM providers p JOIN food_listings fl ON p.Provider_ID=fl.Provider_ID GROUP BY p.Type ORDER BY Total_Quantity DESC")
    fig5 = go.Figure(go.Funnel(
        y=df5["Type"], x=df5["Total_Quantity"],
        marker=dict(color=COLORS),
        textinfo="value+percent initial",
        textfont=dict(color="white")
    ))
    fig5.update_layout(**CL)
    st.plotly_chart(fig5, use_container_width=True)
    hdiv()

    sec("6️⃣ Top 10 Receivers by Claims")
    df6  = run_query("SELECT r.Name, COUNT(c.Claim_ID) AS Total_Claims FROM receivers r JOIN claims c ON r.Receiver_ID=c.Receiver_ID GROUP BY r.Name ORDER BY Total_Claims DESC LIMIT 10")
    fig6 = px.bar(df6, x="Total_Claims", y="Name", orientation="h",
                  color="Total_Claims", color_continuous_scale="Greens")
    fig6.update_layout(**CL)
    st.plotly_chart(fig6, use_container_width=True)