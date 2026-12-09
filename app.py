import plotly.express as px
import streamlit as st

from db import run_query

st.set_page_config(
    page_title="Zomato Restaurant Analytics",
    page_icon="🍽️",
    layout="wide",
)

BLUE = "#0068c9"


def hbar(df, x, y, title, key):
    """Horizontal bar chart, shown directly on the page."""
    fig = px.bar(df, x=x, y=y, orientation="h", title=title,
                 color_discrete_sequence=[BLUE])
    fig.update_layout(yaxis={"categoryorder": "total ascending", "title": ""})
    st.plotly_chart(fig, width="stretch", key=key)


# ---------- Sidebar filters ----------
st.sidebar.header("Filters")
cities = ["All cities"] + run_query("cities_list")["city"].tolist()
city = st.sidebar.selectbox("City", cities)
min_rating = st.sidebar.slider("Minimum rating", 0.0, 5.0, 0.0, 0.1)

# ---------- Title and headline numbers ----------
st.title("🍽️ Zomato Restaurant Analytics")
st.caption(
    "EDA over the Zomato Restaurants dataset (Kaggle: shrutimehta/zomato-restaurants-data) "
    "— cuisine popularity, price-vs-rating, and geographic distribution, all computed in DuckDB."
)

total = run_query("total_restaurants")["total"][0]
corr = run_query("price_correlation")
k1, k2, k3 = st.columns(3)
k1.metric("Restaurants in dataset", f"{total:,}")
k2.metric("Cost vs. rating correlation", corr["corr_raw_cost"][0])
k3.metric("Price-tier vs. rating correlation", corr["corr_price_tier"][0])

# ---------- Geographic distribution ----------
st.divider()
st.header("Geographic distribution")
g1, g2 = st.columns(2)
with g1:
    by_country = run_query("by_country")
    fig = px.bar(by_country, x="country_name", y="restaurants",
                 title="Restaurants by country", color_discrete_sequence=[BLUE])
    fig.update_layout(xaxis_title="")
    st.plotly_chart(fig, width="stretch", key="chart_by_country")
with g2:
    hbar(run_query("top_cities"), "restaurants", "city",
         "Top 20 cities by restaurant count", key="chart_top_cities")

# ---------- Cuisine popularity and quality ----------
st.divider()
st.header("Cuisine popularity & quality")
c1, c2 = st.columns(2)
with c1:
    hbar(run_query("cuisine_popular", min_count=20),
         "restaurants", "cuisine", "Most common cuisines",
         key="chart_cuisine_popular")
with c2:
    hbar(run_query("cuisine_rated", min_count=20),
         "avg_rating", "cuisine",
         "Highest-rated cuisines (min. 20 restaurants)",
         key="chart_cuisine_rated")

# ---------- Price vs rating ----------
st.divider()
st.header("Price vs. rating")
p1, p2 = st.columns(2)
with p1:
    tier = run_query("rating_by_tier")
    fig = px.bar(tier, x="price_tier", y="avg_rating",
                 title="Average rating by price tier (1=cheap, 4=expensive)",
                 color_discrete_sequence=[BLUE])
    fig.update_xaxes(type="category")
    st.plotly_chart(fig, width="stretch", key="chart_rating_by_tier")
with p2:
    st.markdown("**Online delivery vs. avg rating**")
    st.dataframe(run_query("delivery_effect"), hide_index=True, width="stretch")
    st.markdown("**Table booking vs. avg rating**")
    st.dataframe(run_query("booking_effect"), hide_index=True, width="stretch")

# ---------- Best value ----------
st.divider()
st.header("Best value restaurants in India (rating ≥ 4.0, ranked by rating per rupee spent)")
st.dataframe(run_query("best_value", min_votes=50),
             hide_index=True, width="stretch")

# ---------- Explore restaurants ----------
st.divider()
st.header(f"Explore restaurants — {city}, rating ≥ {min_rating:.1f}")
st.dataframe(run_query("explore", city=city, min_rating=min_rating),
             hide_index=True, width="stretch")