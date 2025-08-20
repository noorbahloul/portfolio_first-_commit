import streamlit as st 
st.title (" My Projects 💼")
st.write(" I started learning python reacently because i like turning ideas into functional ,user-friendly apps , i have already built small projects like aviation app ,to do list , chekpiont app and others : ")
col1 , col2 , col3  = st.columns(3)
#----------------------------------------------------
with col1 : 
    st.header(" SMARTFLY ")
    st.write(" a simple web app that helps users sumilate the transaction of choosing airlines ,buying tickets ...")
    st.markdown("https://github.com/noorbahloul/APP1_SMARTFLY_NEW")
#----------------------------------------------------        
with col2 : 
    st.header(" Checkpoint app ")
    st.write(" python code where user can add task and edit it  ")
    st.markdown("https://github.com/noorbahloul/checkpointlastcommit/blob/master/new%20tp.py")
#----------------------------------------------------
with col3: 
    st.header(" draw with turtle ")
    st.write(" python code which draw the national print Zeleeg ")
    st.markdown("https://github.com/noorbahloul/turtle_proj")
#----------------------------------------------------
st.write("check my github for more ")
st.markdown("https://github.com/noorbahloul")
        

