import streamlit as st 
st.title('Hello')
st.subheader('welcome to my page')
st.text('how are you doing')
st.write('choose your fav programming language')
language=st.selectbox('you fav langauge',['python','c','java'])
st.write(f"you choose{language}.Excellent choice")
st.success("your choice is shown")