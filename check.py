import streamlit as st
import requests as dat
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
API_KEY = "49d18671f97b1f157a1f498674aff9fe"

st.set_page_config(page_title="Weather", layout="wide")

with st.sidebar:
    st.markdown("## 📌 BẢN UPDATE v1.0")
    st.write("+1 web weather")
    st.write("-1 aura :V")

    st.markdown("---")

    st.markdown("## 📖 HƯỚNG DẪN SỬ DỤNG")
    st.write("Bước 1: Xác minh bạn là người")
    st.write("Bước 2: Bật nhạc")
    st.write("Bước 3: Nhập thành phố")
    st.write("Bước 4: Submit")

    st.image("Khong_Co_Tieu_e86_20240610192052.png", caption="Hi ")

st.title("⛅ WEATHER 🌧️")

st.write("☑️ WAIT, are you a human ?")

st.audio("Pine_Horror_Remake_sound.wav")

st.write("👀 ê, bạn có phải là con người ko?")

city = st.text_input("City:")

if st.button("Submit"):
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
    try:
        data = dat.get(url).json()
        if str(data["cod"]) == "200":
            name = data['name']
            main = data['weather'][0]['main']
            description = data['weather'][0]['description']
            temp = data['main']['temp']
            humidity = data['main']['humidity']
            wind_speed = data['wind']['speed']
            st.subheader(name)
            st.write(f"**Main:**{main}")
            st.write(f"**Description:**{description}")
            st.write(f"**Temperature:**{temp}°C")
            st.write(f"**Humidity:**{humidity}%")
            st.write(f"**Wind Speed:**{wind_speed}m/s")
        else:
            st.error(data["message"])
    except dat.exceptions.RequestException as e:
        st.error(str(e))

st.write("xem nè")

st.image("art.JPG", caption="đẹp")