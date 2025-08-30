import streamlit as st
import pandas as pd
import numpy as np
st.title("hello ARPIT")

st.write("display")
df = pd.DataFrame({
    'first coloumn':[1,2,3,4,5],
    'second coloumn':[6,7,8,9,2]
})

st.write(df)

#line chart
chart_data = pd.DataFrame(
    np.random.randn(20,3),columns = ['a','b','c']
    )
st.line_chart(chart_data)