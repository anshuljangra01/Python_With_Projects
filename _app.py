import streamlit as st
import pandas as pd

st.title("My First Basic App")
st.write("Hello! Here is a simple table of data:")

df = pd.DataFrame({"Name": ["Aarav", "Priya"], "Score": [85, 92]})
st.dataframe(df)



st.metric(label="Total Sales", value="$12,450", delta="+15% change")
st.metric(label="Server Delay", value="42 ms", delta="-4 ms", delta_color="inverse")

import streamlit as st

col1, col2, col3 = st.columns(3)

with col1:
    st.header("Column 1")
    st.write("Some text here.")

with col2:
    st.header("Column 2")
    st.write("Some numbers here.")

with col3:
    st.header("Column 3")
    st.write("An image or chart here.")

# buttons and Balloons 
import streamlit as st

if st.button("Click to Celebrate!"):
    st.write("Button was clicked!")
    st.balloons()


# native Line chart and bar chart
import streamlit as st
import pandas as pd
import numpy as np

chart_data = pd.DataFrame(
    np.random.randn(20, 2),
    columns=['Product A', 'Product B']
)

st.subheader("Line Chart")
st.line_chart(chart_data)

st.subheader("Bar Chart")
st.bar_chart(chart_data)

# slide bar 
import streamlit as st

# user_profile = st.sidebar.selectbox("User Role", ["Admin", "Member", "Guest"])

# # This stays on the main page
# st.title("Main Content Area")
# st.write(f"Viewing dashboard as: {user_profile}")


# file uploader



uploaded_file = st.file_uploader("Upload a CSV dataset file", type=["csv"])

if uploaded_file is not None:
    # Read the file directly into a pandas dataframe
    dataframe = pd.read_csv(uploaded_file)
    st.dataframe(dataframe)



