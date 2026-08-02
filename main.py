import streamlit as st
import pickle

# Load model yang sudah dilatih (pastikan diabetes_model.sav ada di folder yang sama)
try:
    diabetes_model = pickle.load(open('diabetes_model.sav', 'rb'))
except Exception as e:
    st.error(f"Gagal memuat model: {e}")

st.title("Prediksi Diabetes")

st.write("Silakan masukkan data pasien untuk memprediksi kemungkinan terkena diabetes:")    

# Membuat layout 2 kolom untuk form input
col1, col2 = st.columns(2)

with col1:
    Pregnancies = st.text_input("Jumlah Kehamilan (Pregnancies)", value="0")
    BloodPressure = st.text_input("Tekanan Darah (Blood Pressure)", value="70")
    Insulin = st.text_input("Insulin", value="79")
    DiabetesPedigreeFunction = st.text_input("Diabetes Pedigree Function", value="0.471")

with col2:
    Glucose = st.text_input("Glukosa (Glucose)", value="100")
    SkinThickness = st.text_input("Ketebalan Kulit (Skin Thickness)", value="20")
    BMI = st.text_input("BMI (Body Mass Index)", value="25.0")
    Age = st.text_input("Usia (Age)", value="30")

# Code untuk prediksi
diabetes_diagnosis = ''

# Tombol untuk melakukan prediksi
if st.button("Prediksi Diabetes"):
    try:
        # Konversi input menjadi float
        input_data = [[
            float(Pregnancies), 
            float(Glucose), 
            float(BloodPressure), 
            float(SkinThickness), 
            float(Insulin), 
            float(BMI), 
            float(DiabetesPedigreeFunction), 
            float(Age)
        ]]
        
        # Lakukan prediksi dengan model
        diabetes_prediction = diabetes_model.predict(input_data)
        
        if (diabetes_prediction[0] == 1):
            diabetes_diagnosis = 'Pasien terindikasi **Positif Diabetes**.'
            st.error(diabetes_diagnosis)
        else:
            diabetes_diagnosis = 'Pasien terindikasi **Negatif Diabetes**.'
            st.success(diabetes_diagnosis)
    except ValueError:
        st.warning("Mohon masukkan angka yang valid untuk semua kolom input.")
    except Exception as e:
        st.error(f"Terjadi kesalahan saat melakukan prediksi: {e}")
