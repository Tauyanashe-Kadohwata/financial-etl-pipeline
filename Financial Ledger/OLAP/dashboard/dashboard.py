import streamlit as st
import pandas as pd
import snowflake.connector

@st.cache_resource
def init_connection():
    return snowflake.connector.connect(
        # TOML secrets
        user=st.secrets["snowflake"]["user"],
        password=st.secrets["snowflake"]["password"],
        account=st.secrets["snowflake"]["account"],
        warehouse=st.secrets["snowflake"]["warehouse"],
        database=st.secrets["snowflake"]["database"],
        schema=st.secrets["snowflake"]["schema"]
    )

conn = init_connection()
st.success("Connected to Snowflake!")

query = "SELECT * FROM VIP_DASHBOARD" 
data_fetched = pd.read_sql(query, conn)

st.write(" ### Top Customers")
st.dataframe(data_fetched)

st.bar_chart(data_fetched.set_index('FIRST_NAME')['TOTAL_BALANCE'])