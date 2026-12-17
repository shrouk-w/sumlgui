import plotly.graph_objects as go
import streamlit as st

import pycountry

#mock data
COUNTRY_CODE = "USA"
DEFAULT_COUNTRY_CODE = "POL"
LATITUDE = 39.5
LONGITUDE = -98.35
PIN = "\U0001F4CD"

def create_map(show_result):
    map_figure = go.Figure()
    map_figure.update_geos(
        scope="world",
        showland=True,
        landcolor="#eeeeee",
        showcountries=True,
    )
    map_figure.update_layout(
        showlegend=False,
        margin=dict(l=0, r=0, t=0, b=0),
        height=770,
    )

    if show_result:
        map_figure.update_geos(
            lonaxis_range=[LONGITUDE - 60, LONGITUDE + 60],
            lataxis_range=[LATITUDE - 30, LATITUDE + 30],
        )

        map_figure.add_choropleth(
            locations=[COUNTRY_CODE],
            locationmode="ISO-3",
            z=[1],
            colorscale=["#93c5fd", "#93c5fd"],
            showscale=False,
            hovertemplate=COUNTRY_CODE.__str__()+"<extra></extra>",
        )
        map_figure.add_scattergeo(
            lat=[LATITUDE],
            lon=[LONGITUDE],
            mode="markers",
            marker=dict(size=12, color="#b91c1c"),
            hovertemplate="%{lat:.2f}, %{lon:.2f}<extra></extra>",
        )
    else:
        map_figure.update_geos(
            projection_type="equirectangular",
            projection_scale=1,
            center_lat=0,
            center_lon=0,
            lonaxis_range=[-180, 180],
            lataxis_range=[-90, 90],
        )

        map_figure.add_choropleth(
            locations=[DEFAULT_COUNTRY_CODE],
            locationmode="ISO-3",
            z=[1],
            colorscale=["rgba(0,0,0,0)", "rgba(0,0,0,0)"],
            marker_line_width=0,
            showscale=False,
            hoverinfo="skip",
        )

    return map_figure


st.set_page_config(page_title="Photo geographic prediction", layout="wide")
st.title("Photo geographic prediction")

map_column, upload_column = st.columns([2, 1])

with upload_column:
    with st.form("photo_upload"):
        photo = st.file_uploader("Upload your photo", type=["jpg", "jpeg", "png"])
        submitted = st.form_submit_button("Make a prediction")

    if submitted and photo is None:
        st.warning("Upload your photo first")

show_result = submitted and photo is not None

with map_column:
    st.plotly_chart(create_map(show_result), width="stretch")
    if show_result:
        st.caption(
            f"Model prediction: {COUNTRY_CODE}, {PIN} {LATITUDE:.2f}, {LONGITUDE:.2f}"
        )
