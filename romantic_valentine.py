import streamlit as st

st.set_page_config(page_title="Valentine Proposal 💌", page_icon="❤️")

# Title with hearts
st.markdown("<h1 style='text-align: center; color: red;'>💖 Will You Be My Valentine? 💖</h1>", unsafe_allow_html=True)

# Background message
st.write("This day is all about love, roses, and sweet surprises... 🌹")

name = st.text_input("Enter your name:")
if name:
    st.markdown(f"<h2 style='color: pink;'>Dear {name},</h2>", unsafe_allow_html=True)
    st.markdown("### On this Valentine's Day, I want to ask you something straight from my heart... ❤️")

    choice = st.radio("Your answer:", ["Yes 💕", "No 😢", "Maybe 🤔"])

    if choice == "Yes 💕":
        st.balloons()
        st.success("🎉 You said YES! My heart is dancing with joy! 💃🕺")
        st.markdown("<h2 style='text-align: center; color: red;'>Forever Yours 💞</h2>", unsafe_allow_html=True)
        st.image(
            "https://cdn.pixabay.com/photo/2017/01/31/20/14/valentines-day-2025310_1280.png",
            caption="A bouquet of love just for you 🌹",
            use_container_width=True
        )
    elif choice == "No 😢":
        st.error("😢 Even if you said no, my love and respect for you will always remain.")
    else:
        st.info("🤔 Maybe means there's still hope... and hope is the most romantic thing of all 🌸")
