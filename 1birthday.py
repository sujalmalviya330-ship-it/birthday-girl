import streamlit as st

st.set_page_config(
    page_title="🎂 Birthday Surprise",
    page_icon="🎉",
    layout="centered"
)

st.title("🎉🎂 Birthday Surprise 🎂🎉")
st.write("✨ A small surprise made with love ✨")
st.markdown("---")

name = st.text_input("🎁 Enter Your Name")

if st.button("💖 Open Surprise 💖"):
    if name == "":
        st.warning("😄 Please apna naam to likhiye pehle!")
    else:
        st.success(f"🎂 Happy Birthday {name} 🥳🎉")

        st.markdown(
            f"""
            💐 **{name}, aaj ka din sirf tumhare liye hai!** 💐  

            🌸 *Dua hai meri rab se yeh,*  
            🌸 *Khushiyon se bhari rahe tumhari zindagi har pal,*  
            🌸 *Muskurahat kabhi chehre se na jaye,*  
            🌸 *Aur har sapna tumhara poora ho kal!* ✨  

            🎈 *Janamdin ki hardik shubhkamnayein!* 🎈
            """
        )

        st.markdown("---")

        st.write("💌 **Special Message:**")
        st.info("Hamesha aise hi haste raho 😊, mehnat karte raho 💪 aur apne sapno ko kabhi chhodna mat 🌟")

        st.balloons()
        st.snow()