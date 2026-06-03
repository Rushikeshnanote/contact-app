import requests
import streamlit as st
import pandas as pd

st.set_page_config(page_title ="contact app 📞", page_icon =" ☏ ")

st.title("Contact App using api")

st.write("Click the button bellow to fetch the data from api")

if st.button("Fetch Data"):
    st.success("Data fetched Succefully")
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    users = response.json()

    user_list = []

    for user in users:
        user_data = {
            "id": user["id"],
            "Name": user["name"],
            "Username": user["username"],
            "Email": user["email"],
            "Phone": user["phone"],
            "city": user["address"]["city"],
            "Company": user["company"]["name"],
        }
        user_list.append(user_data)
            
    df = pd.DataFrame(user_list)
    st.subheader("User information")
    st.dataframe(df,use_container_width=True)

