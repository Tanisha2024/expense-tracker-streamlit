import streamlit as st 
st.header('STUDENT GRADE')
name=st.text_input("enter the name")
no_of_subjects=st.number_input('enter the subjects',step=1)
marks=[]
for i in range(no_of_subjects):
    mark=st.number_input(f'enter the marks {i+1}')
    marks.append(mark)
st.subheader("result summary")
avg=sum(marks)/no_of_subjects
highest=max(marks)
lowest=min(marks)
if (avg>=90):
    st.write("The grade is : A")
    st.write("your are in the top")
elif (avg>=75):
    st.write("the grade is :B")
elif (avg>=65):
    st.write("The grade is :C")
else:
    st.write("The grade is :D")
st.write('name',name)
st.write('avg',avg)
st.write('highest',highest)
st.write('lowest',lowest)
st.bar_chart(marks)