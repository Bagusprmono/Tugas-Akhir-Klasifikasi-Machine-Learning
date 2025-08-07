import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load('models/random_forest_model.pkl')

st.title('Aplikasi Prediksi Pasien DBD')
st.title('Berdasarkan Hematologi')
st.header('Input Data')

def reset_inputs():
    for key in st.session_state.keys():
        del st.session_state[key]

col1, col2 = st.columns(2)

with col1:
    Gender = st.selectbox('Gender', ['Male', 'Female'], key='Gender')
    Age = st.number_input('Age', min_value=0, max_value=100, key='Age')
    Hemoglobin = st.number_input('Hemoglobin(g/dl)', min_value=0.0, max_value=17.5, key='Hemoglobin')
    Neutrophils = st.number_input('Neutrophils(%)', min_value=0.0,max_value=60.0, key='Neutrophils')
    Lymphocytes = st.number_input('Lymphocytes(%)', min_value=0.0, max_value=56.0, key='Lymphocytes')
    Monocytes = st.number_input('Monocytes(%)', min_value=0.0, max_value=9.0, key='Monocytes')
    Eosinophils = st.number_input('Eosinophils(%)', min_value=0.0, max_value=9.0, key='Eosinophils')
    RBC = st.number_input('RBC', min_value=0.0, max_value=7.0, key='RBC')
    HCT = st.number_input('HCT(%)', min_value=0.0, max_value=52.0, key='HCT')
    

with col2:
    MCV = st.number_input('MCV(fl)', min_value=0.0, max_value=100.0,key='MCV')
    MCH = st.number_input('MCH(pg)', min_value=0.0, max_value=34.0,key='MCH')
    MCHC = st.number_input('MCHC(g/dl)', min_value=0.0, max_value=35.0, key='MCHC')
    RDW_CV = st.number_input('RDW-CV(%)', min_value=0.0, max_value=21.3, key='RDW_CV')
    Total_Platelet_Count = st.number_input('Total Platelet Count(/cumm)', min_value=0.0, max_value=300000.0, key='Total_Platelet_Count')
    MPV = st.number_input('MPV(fl)', min_value=0.0, max_value=11.2, key='MPV')
    PDW = st.number_input('PDW(%)', min_value=0.0, max_value=18.0, key='PDW')
    PCT = st.number_input('PCT(%)', min_value=0.0, max_value=234.0, key='PCT')
    Total_WBC_Count = st.number_input('Total WBC count(/cumm)', min_value=0.0, max_value=14900.0, key='Total_WBC_Count')


def is_valid_input():
    inputs = [
        Age, Hemoglobin, Neutrophils, Lymphocytes, Monocytes, Eosinophils,
        RBC, HCT, MCV, MCH, MCHC, RDW_CV,
        Total_Platelet_Count, MPV, PDW, PCT, Total_WBC_Count
    ]
    return all(value > 0 for value in inputs)


if st.button('Prediksi'):
    if not is_valid_input():
        st.warning('Harap lengkapi semua input terlebih dahulu sebelum melakukan prediksi.')
    else:
        gender_map = {'Male': 1, 'Female': 0}
        Gender_encoded = gender_map[Gender]

        input_data = pd.DataFrame({
            'Gender': [Gender_encoded],
            'Age': [Age],
            'Hemoglobin(g/dl)': [Hemoglobin],
            'Neutrophils(%)': [Neutrophils],
            'Lymphocytes(%)': [Lymphocytes],
            'Monocytes(%)': [Monocytes],
            'Eosinophils(%)': [Eosinophils],
            'RBC': [RBC],
            'HCT(%)': [HCT],
            'MCV(fl)': [MCV],
            'MCH(pg)': [MCH],
            'MCHC(g/dl)': [MCHC],
            'RDW-CV(%)': [RDW_CV],
            'Total Platelet Count(/cumm)': [Total_Platelet_Count],
            'MPV(fl)': [MPV],
            'PDW(%)': [PDW],
            'PCT(%)': [PCT],
            'Total WBC count(/cumm)': [Total_WBC_Count]
        })

        prediction = model.predict(input_data)[0]

        if prediction == 0:
            st.success('Hasil Prediksi: Bukan DBD')
            st.info('Kondisi Anda tidak terindikasi DBD berdasarkan data hematologi yang dimasukkan.')
            st.markdown("""
            **Tips Kesehatan:**
            - Tetap jaga kebersihan lingkungan untuk mencegah perkembangbiakan nyamuk.
            - Perbanyak konsumsi air putih.
            - Istirahat cukup dan konsumsi makanan bergizi.
            """)
        elif prediction == 1:
            st.warning('Hasil Prediksi: Dengue Fever (DF)')
            st.markdown("""
            **Saran:**
            - Segera konsultasikan dengan dokter untuk pemeriksaan lanjutan.
            - Perbanyak minum air putih untuk mencegah dehidrasi.
            - Istirahat total di rumah.
            - Pantau terus suhu tubuh dan gejala lain.
            """)
            st.markdown("""
            **Tips Pencegahan Komplikasi:**
            - Hindari obat yang mengandung aspirin.
            - Konsumsi makanan bergizi untuk meningkatkan daya tahan tubuh.
            """)
        elif prediction == 2:
            st.error('Hasil Prediksi: Dengue Hemorrhagic Fever (DHF)')
            st.markdown("""
            **Saran Penting:**
            - Segera ke fasilitas kesehatan untuk mendapatkan penanganan medis!
            - DHF dapat menyebabkan perdarahan serius dan membutuhkan pemantauan ketat.
            - Jangan menunda untuk tes laboratorium tambahan sesuai rekomendasi dokter.
            """)
            st.markdown("""
            **Tips Awal Penanganan:**
            - Jaga asupan cairan tubuh.
            - Hindari aktivitas berat.
            - Pantau tanda-tanda seperti perdarahan, muntah terus-menerus, atau nyeri perut hebat.
            """)


