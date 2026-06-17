import streamlit as st
import pandas as pd

st.set_page_config(page_title="Urban Symbiosis Network", page_icon="🔗", layout="wide")

'''
# 🔗 Urban Symbiosis Network
The heart of the platform.

In nature, symbiosis means different species helping each other survive.
In cities, we can create the same thing — connecting businesses, organisations,
and communities so one's waste becomes another's resource.
'''

st.divider()

st.subheader("Known Urban Symbiosis Opportunities")
st.caption("Businesses and communities can discover partnerships that benefit everyone.")

partnerships = pd.DataFrame({
    "By-product / Waste": [
        "Restaurant food waste",
        "Greywater (sinks, showers)",
        "Building heat waste",
        "Brewery spent grain",
        "Coffee grounds",
        "Cardboard packaging",
        "Surplus food (markets, cafes)",
        "Office paper & printing waste",
    ],
    "→ New Resource For": [
        "Community composting hubs",
        "Garden & toilet irrigation",
        "District heating for homes",
        "Local bakeries / urban farms",
        "Compost or mushroom growing",
        "Local reprocessing businesses",
        "Community fridges / food banks",
        "Paper recycling mills",
    ],
    "CO₂ Impact": ["High", "Medium", "High", "Medium", "Low", "Medium", "Low", "Medium"],
    "Economic Benefit": ["High", "Medium", "High", "Medium", "Low", "Medium", "High", "Low"],
})

st.dataframe(partnerships, use_container_width=True, hide_index=True)

st.divider()
st.subheader("Featured Chain: Restaurant Food Waste → Local Food Production")
st.caption("Follow one waste stream through the city's circular economy")

chain = [
    ("🍽️", "Restaurant & household food waste",
     "Collected nightly instead of sent to landfill — an untapped resource"),
    ("🏭", "Community composting hub",
     "Processed into rich compost over 6–8 weeks at a local facility"),
    ("🌱", "Urban gardens & allotments",
     "Compost improves soil health — enabling fresh local produce"),
    ("🏪", "Local food market",
     "Residents buy local — shorter supply chains, less packaging"),
    ("🚛", "Fewer delivery lorries",
     "Local sourcing cuts long-distance transport significantly"),
    ("🌍", "Reduced transport emissions",
     "Measurable CO₂ reduction across the city's food system"),
]

for i, (icon, title, desc) in enumerate(chain):
    ca, cb = st.columns([1, 9])
    with ca:
        st.markdown(f"### {icon}")
    with cb:
        st.markdown(f"**{title}**  \n{desc}")
    if i < len(chain) - 1:
        st.markdown("&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;⬇️")

st.divider()
st.subheader("Find Your Partnership")
st.caption("Tell us what your business or community produces as a by-product.")

resource = st.selectbox("What does your organisation produce as a by-product or surplus?", [
    "Food / organic waste",
    "Heat or steam",
    "Greywater",
    "Cardboard or paper",
    "Wood or timber offcuts",
    "Metal scrap",
    "Cooking oil or fats",
    "Surplus prepared food",
    "Plastic offcuts",
])

suggestions = {
    "Food / organic waste": [
        "Community composting hubs", "Urban farm networks",
        "Animal feed suppliers (approved routes)", "Anaerobic digestion / biogas facilities",
    ],
    "Heat or steam": [
        "District heating networks", "Greenhouse and polytunnel growers",
        "Swimming pools and leisure centres",
    ],
    "Greywater": [
        "Market gardeners and allotments", "Car washes (treated greywater)",
        "Street and park cleaning services",
    ],
    "Cardboard or paper": [
        "Local recycling processors", "Schools (arts and crafts)",
        "Packaging reuse schemes", "Community composting (non-glossy card)",
    ],
    "Wood or timber offcuts": [
        "Community workshops and makerspaces", "Schools and colleges",
        "Furniture upcyclers", "Community garden raised beds",
    ],
    "Metal scrap": [
        "Local metal recyclers", "Sculptors and artists",
        "Engineering and vocational schools",
    ],
    "Cooking oil or fats": [
        "Biodiesel producers", "Soap makers",
        "Approved animal feed processors",
    ],
    "Surplus prepared food": [
        "Community fridges", "Food banks and shelters",
        "Staff and volunteer meals", "School breakfast clubs",
    ],
    "Plastic offcuts": [
        "Plastic recycling processors", "3D printing co-operatives",
        "Schools (design and technology)",
    ],
}

st.success("**Suggested partners in the network:**")
for s in suggestions.get(resource, []):
    st.write(f"• {s}")
