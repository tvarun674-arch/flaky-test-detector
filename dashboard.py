import streamlit as st,json
from collections import Counter
st.title('Test reliability dashboard')
rows=json.load(open('results.json')); counts=Counter(r['status'] for r in rows)
st.bar_chart(dict(counts)); st.dataframe(rows)
st.write('Inconsistent' if counts['pass'] and counts['fail'] else 'No mixed outcomes observed')
