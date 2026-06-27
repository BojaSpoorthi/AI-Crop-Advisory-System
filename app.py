import streamlit as st
from google import genai
from dotenv import load_dotenv
import os
from PIL import Image
import time

st.set_page_config(
page_title="AI Crop Advisory System",
page_icon="🌾",
layout="wide"
)

load_dotenv()

client = genai.Client(
api_key=os.getenv("GEMINI_API_KEY")
)

st.title("🌾 AI-Powered Crop Advisory System")
st.caption("Smart Farming Recommendations using Generative AI")

language = st.selectbox(
"🌍 Select Language",
["English", "Telugu", "Hindi"]
)

st.sidebar.title("🌾 Crop Advisory")

page = st.sidebar.radio(
"📂 Navigation",
[
"🏠 Home",
"🌱 Crop Advisory",
"📷 Disease Detection",
"🧮 Fertilizer Calculator",
"🤖 AI Chatbot",
"🌦 Weather Forecast",
"💰 Market Price",
"📰 Farming News"
]
)

if page == "🌱 Crop Advisory":

    st.header("🌱 Crop Advisory")

    crop = st.selectbox(
        "Select Crop",
        [
            "Rice",
            "Cotton",
            "Maize",
            "Wheat",
            "Groundnut",
            "Sugarcane",
            "Tomato",
            "Potato",
            "Chilli",
            "Mango"
        ]
    )

    soil = st.selectbox(
        "Soil Type",
        ["Clay", "Sandy", "Loamy", "Black Soil"]
    )

    season = st.selectbox(
        "Season",
        ["Kharif", "Rabi", "Summer"]
    )

    if st.button("🚀 Get AI Advice"):

        prompt = f"""
        You are an expert agricultural advisor.

        Answer in {language} language.

        Crop Name: {crop}
        Soil Type: {soil}
        Season: {season}

        Provide:

        1. Suitable Fertilizers
        2. Irrigation Recommendations
        3. Common Diseases
        4. Disease Prevention Methods
        5. Expected Yield Improvement Tips

        Format the answer with clear headings and bullet points.
        """

        try:
            with st.spinner("Generating AI recommendations..."):

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )

            st.success("Advice Generated Successfully!")
            st.markdown(response.text)

        except Exception as e:
            st.warning("⚠️ Gemini server is temporarily busy. Please try again.")
    
elif page == "🧮 Fertilizer Calculator":

    st.header("🧮 Fertilizer Calculator")

    crop = st.selectbox(
        "Select Crop",
        ["Rice", "Cotton", "Maize", "Wheat"]
    )

    area = st.number_input(
        "Land Area (Acres)",
        min_value=1,
        value=1
    )

    if st.button("Calculate Fertilizer"):

        if crop == "Rice":
            urea = area * 50
            dap = area * 25

        elif crop == "Cotton":
            urea = area * 40
            dap = area * 20

        elif crop == "Maize":
            urea = area * 45
            dap = area * 22

        else:
            urea = area * 35
            dap = area * 18

        st.success(f"Recommended Urea: {urea} kg")
        st.success(f"Recommended DAP: {dap} kg")

elif page == "🤖 AI Chatbot":

    st.header("🤖 AI Farming Chatbot")

    farmer_question = st.text_input(
        "Ask any farming-related question"
    )

    if st.button("💬 Ask AI"):

        if farmer_question:

            try:
                with st.spinner("Thinking..."):

                    response = client.models.generate_content(
                        model="gemini-2.5-flash-lite",
                        contents=f"""
                        You are an agricultural expert.

                        Answer in {language} language.

                        {farmer_question}
                        """
                    )

                st.markdown(response.text)

            except Exception as e:
                st.error("Unable to generate answer.")
                st.write(e)

        else:
            st.warning("Please enter a question.")

elif page == "🌦 Weather Forecast":

    st.header("🌦 Weather Forecast")

    location = st.text_input(
        "Enter Location"
    )

    if st.button("Get Weather Advice"):

        weather_prompt = f"""
        Provide weather forecast for {location}.

        Include:

        1. Temperature
        2. Humidity
        3. Rainfall Chances
        4. Farming Recommendations

        Answer in {language} language.
        """

        try:

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=weather_prompt
            )

            st.markdown(response.text)

        except Exception as e:
            st.error("Unable to fetch weather information.")
            st.write(e)

elif page == "💰 Market Price":

    st.header("💰 Market Price")

    crop = st.selectbox(
        "Select Crop",
        ["Rice", "Cotton", "Maize", "Wheat","Groundnut"]
    )

    prices = {
        "Rice": "₹2200 per quintal",
        "Cotton": "₹7000 per quintal",
        "Maize": "₹1800 per quintal",
        "Wheat": "₹2400 per quintal",
        "Groundnut": "₹6000 per quintal"
    }

    if st.button("Check Price"):
        st.success(prices[crop])
    
elif page == "📰 Farming News":

    st.header("📰 Farming News")

    if st.button("Get Latest Farming News"):

        news_prompt = f"""
        Give 5 latest agriculture and farming news updates in India.

        Answer in {language} language.

        Use bullet points.
        """

        try:

            response = client.models.generate_content(
                model="gemini-2.5-flash-lite",
                contents=news_prompt
            )

            st.markdown(response.text)

        except Exception as e:
            st.error("Unable to fetch farming news.")
            st.write(e)
        
elif page == "📷 Disease Detection":

    st.header("📷 Plant Disease Detection")

    uploaded_file = st.file_uploader(
        "Upload Plant Leaf Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file)

        st.image(
            image,
            caption="Uploaded Plant Leaf",
            use_container_width=True
        )

        if st.button("🔍 Detect Disease"):

            try:

                with st.spinner("Analyzing Leaf Image..."):

                    response = client.models.generate_content(
                        model="gemini-2.5-flash-lite",
                        contents=[
                            image,
                            f"""
                            Analyze this plant leaf image carefully.

                            Answer in {language} language.

                            Rules:

                            1. If the plant looks healthy and no disease symptoms are visible,
                               clearly say:
                               "No disease detected. The plant appears healthy."

                            2. If disease symptoms are visible, provide:

                               - Disease Name
                               - Symptoms
                               - Possible Causes
                               - Treatment
                               - Prevention Tips

                            3. Do not guess diseases if symptoms are not clearly visible.

                            4. Keep the answer simple and farmer-friendly.
                            """
                        ]
                    )

                st.success("Analysis Complete")

                st.markdown(response.text)

            except Exception as e:

                st.error("Unable to analyze image.")
                st.write(e)
                            
if page == "🏠 Home":

    st.header("🌾 AI-Powered Crop Advisory System")

    st.markdown("""
    ### Welcome to Smart Farming Assistant 🚜

    This system helps farmers make better decisions using Artificial Intelligence.

    #### Features:
    - 🌱 Crop Advisory
    - 🧮 Fertilizer Calculator
    - 🤖 AI Farming Chatbot
    - 🌦 Weather Forecast
    - 💰 Market Price Information
    - 📰 Farming News
    - 📷 Plant Disease Detection
    - 🌍 Multi-Language Support
    """)
    
    st.divider()
    st.subheader("📊 Project Statistics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="🌱 Supported Crops",
            value="10"
        )

    with col2:
        st.metric(
            label="🌍 Languages",
            value="3"
        )

    with col3:
        st.metric(
            label="⚙ Features",
            value="7"
        )

    with col4:
        st.metric(
            label="🤖 AI Powered",
            value="Yes"
        )
        st.divider()

