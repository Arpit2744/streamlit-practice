import streamlit as st
import pandas as pd
st.title("greetings")

name = st.text_input("enter you name")

age = st.slider("select your age: ",0,100,21)
st.write(f"you age is {age}")

options = ['c++','python','java','C']
choice = st.selectbox("enter your fav image: ",options)
st.write(f"you selected {choice}")

if name:
    st.write(f"hello, {name}")

data = {
    'name':['arpit','kallu','kallia','danno'],
    'age':[20,21,22,23],
    'city':['meerut','nagpur','dholakpur','chamakchallo']
}
df = pd.DataFrame(data)
df.to_csv("sampledata.csv")
st.write(df)

uploaded_file = st.file_uploader("choose a csv file",type="csv")
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write(df)