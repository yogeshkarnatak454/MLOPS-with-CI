import streamlit as st

#  streamlit
st.title("Power calculator")
st.write("enter a number to calculate its square,cube,and fifth power ")

#  get user input
n = st.number_input("Enter an integer",value = 5,step=1)
#  calculate results

square = n ** 2
cube = n**3
fifth_power = n **5

#  display results 
st.write(f"the square of {n} is {square}")
st.write(f"the cube of {n} is {cube}")
st.write(f"the fifth_power of {n} is {fifth_power}")