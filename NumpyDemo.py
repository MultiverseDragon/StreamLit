import streamlit as st
dropdown = st.selectbox("Select a grade", ["A", "B", "C", "D", "F"])

if dropdown == "A":
    st.write("You grade is A")
elif dropdown == "B":
    st.write("You grade is B")
elif dropdown == "C":
    st.write("You grade is C")
elif dropdown == "D":
    st.write("You grade is D")
elif dropdown == "F":
    st.write("You grade is F")