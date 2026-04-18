import streamlit as st
import pandas as pd
st.title('practice')
data = {
    "date": ["2026-04-01", "2026-04-02", "2026-04-03"],
    "category": ["Food", "Travel", "Food"],
    "amount": [200, 500, 150]
}

df = pd.DataFrame(data)
st.dataframe(df)
st.title('expenses practice')
#category filter
selected_category=st.selectbox('choose category',df['category'].unique())
filtered_df=df[df['category']==selected_category]
st.dataframe(filtered_df)
#date filter
#month filtering

#calculations
total=filtered_df['amount'].sum()
st.write('total spending',total)
st.write('max',filtered_df['amount'].max())
#charts
st.bar_chart(filtered_df.set_index('category')['amount'])
