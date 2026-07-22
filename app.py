import streamlit as st

st.set_page_config(page_title="Bhasha Doctor AI")
st.title("🩺 Bhasha Doctor AI")
st.write("Namaste! Main tumhari bhasha me madad karunga.")

text = st.text_input("Yaha kuch likho:")
if text:
    st.success(f"Tumne likha: {text}")