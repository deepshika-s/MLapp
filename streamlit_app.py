import streamlit as st

st.title('🎈 Machine Learning App')

st.write('This is ML app!')

df = pd.read_csv('https://raw.githubusercontent.com/dataprofessor/data/refs/heads/master/penguins_cleaned.csv')
df
