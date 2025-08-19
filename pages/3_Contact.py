import streamlit as st 
st.write (" you can reach me on : ")

col1,col2,col3,col4 = st.columns (4)

with col1 :
    st.header("GitHub")
    st.image("https://cdn-icons-png.flaticon.com/512/25/25231.png" ,width=40 )
    st.markdown("https://github.com/noorbahloul")
#----------------------------------------------------
with col2 :
    st.header("Whatsaap")
    st.image("https://cdn-icons-png.flaticon.com/512/733/733585.png" , width=40)
    st.markdown("+213 799 83 00 83")
#----------------------------------------------------
with col3 :
    st.header("email")
    st.image( "https://cdn-icons-png.flaticon.com/512/732/732200.png" ,width=40 )
    st.markdown("bahloulouissalnoor@gmail.com")
#----------------------------------------------------
with col4 :
    st.header("Instagram")
    st.image( "https://cdn-icons-png.flaticon.com/512/2111/2111463.png" ,width=40 )
    st.markdown("https://www.instagram.com/bahloul_ouissal/")
