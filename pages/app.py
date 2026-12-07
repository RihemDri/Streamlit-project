import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px 
import seaborn as sns
import matplotlib.pyplot as plt

# ---- Page config ----
st.set_page_config(page_title="my_app", page_icon="✨", 
                 #  layout="wide"
                   )


st.title("Hello Streamlit!")  
st.header("Welcome to Your First Streamlit App")
st.subheader("This is a subheader")

st.text("This is a simple text element.")
st.text_area('Description')

#display messages 

st.success("This is a success message!")
st.info("This is an info message.")
st.warning("This is a warning message.")
st.error("This is an error message.")

#display code 

st.code(""" x = 10 y= 20 print(x + y) """, language='python')

#DIPLAY  
st.markdown("##  markdown text")
st.markdown("**GRAS** is a markdown text")
st.markdown("*ITALIC* is a markdown text")
st.markdown(""" 
# Products
- Product 1
- Product 2
- Product 3 """)

st.markdown("[Click here](https://www.streamlit.io/) to visit Streamlit's website.")
st.markdown("---------")
# diplay text in diff colors 
st.markdown("<p style='color:blue;'>This is a blue text.</p>", unsafe_allow_html=True)
st.markdown("<p style='color:red;'>This is a red text.</p>", unsafe_allow_html=True)


st.write("This is a simple write element.")

# display image
st.markdown("---------")

st.image("image.jpg", caption="This is a fish ",width=300)

#display Metrics
st.markdown("## Metrics of Sales")
col1, col2 = st.columns(2)
with col1:
    st.metric(
        label="Total Sales",
        value="25,000 DT",
        delta="15%"
    )
with col2:
    st.metric(
        label="Total Customers",
        value="5000",
        delta="25%"
    )

st.markdown("## Display DataFrame")
df= pd.DataFrame(np.random.randn(50 ,3), columns=['A', 'B', 'C'])
a = st.sidebar.number_input("Choose nb lines", min_value=1, max_value=len(df))
st.dataframe(df.head(a))


st.line_chart(df)
st.metric("Average Value of A", round(df['A'].mean(), 2))

 
st.subheader("you personel information")
name = st.text_input("Enter your name")
 
 

level = st.slider("Choose a level", min_value=1, max_value=5)
# Display the selected level
st.write(f"Selected level: {level}")

#Media Elements
st.markdown("---------")

# Audio
st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")
# Video
st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ&list=RDdQw4w9WgXcQ&start_radio=1")
st.markdown("---------")
st.subheader("Display Map")
# Tunisia approximate coordinates (centered near Tunis)
tunisia_lat = 36.8 # latitude
tunisia_lon = 10.18 # longitude

# Create random data around Tunisia
map_data = pd.DataFrame(
  np.random.randn(1000, 2) / [50, 50] + [tunisia_lat, tunisia_lon],
  columns=['lat', 'lon']
)

# Display the map
st.map(map_data, zoom=6)

data = pd.DataFrame({
    'lat': [36.8, 35.82539, 36.50114,50.3],
    'lon': [10.18, 10.63699, 8.78024,4.2],
})
st.map(data, zoom=6)