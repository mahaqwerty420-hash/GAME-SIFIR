import streamlit as st
import random

# Papan tajuk aplikasi
st.title("🎮 Perisian Game AI Sifir Interaktif")
st.write("Sistem AI akan belajar daripada kesilapan anda dan memberi fokus kepada sifir yang lemah!")

# Inisialisasi memori data (State Management)
if "score" not in st.session_state:
    st.session_state.score = 0
if "total_questions" not in st.session_state:
    st.session_state.total_questions = 0
if "weak_tables" not in st.session_state:
    # Memori AI untuk menyimpan rekod sifir yang pengguna kerap salah
    st.session_state.weak_tables = {i: 0 for i in range(1, 13)}

# Fungsi AI untuk memilih nombor berdasarkan kelemahan
def generate_question():
    # Jika ada sifir yang kerap salah (nilai > 0), tingkatkan kebarangkalian sifir tersebut keluar
    weights = [st.session_state.weak_tables[i] + 1 for i in range(1, 13)]
    num1 = random.choices(range(1, 13), weights=weights, k=1)[0]
    num2 = random.randint(1, 12)
    return num1, num2

# Simpan soalan aktif dalam session
if "current_q" not in st.session_state:
    st.session_state.current_q = generate_question()

num1, num2 = st.session_state.current_q
correct_answer = num1 * num2

# Paparan Antaramuka (UI)
st.subheader(f"Soalan: Apakah hasil darab bagi...")
st.header(f"🔢 {num1}  ×  {num2}  =  ?")

# Input daripada pengguna
user_input = st.number_input("Masukkan jawapan anda:", min_value=0, step=1, key="user_ans")

# Butang Hantar
if st.button("Hantar Jawapan"):
    st.session_state.total_questions += 1
    
    if user_input == correct_answer:
        st.success("🎉 BETUL! Bijak sungguh anda!")
        st.session_state.score += 1
        # Kurangkan sedikit 'berat' kelemahan jika betul
        if st.session_state.weak_tables[num1] > 0:
            st.session_state.weak_tables[num1] -= 1
    else:
        st.error(f"❌ SALAH! Jawapan yang betul ialah {correct_answer}.")
        # AI merakam kesilapan: Tambah berat kepada sifir ini supaya ia kerap keluar nanti
        st.session_state.weak_tables[num1] += 2
        st.info(f"💡 AI mengesan anda perlu latihan lebih untuk Sifir {num1}.")

    # Tukar ke soalan baharu
    st.session_state.current_q = generate_question()
    st.rerun()

# Bahagian Statistik & Analisis AI
st.markdown("---")
st.subheader("📊 Analisis Prestasi Anda")
col1, col2 = st.columns(2)
col1.metric("Markah Anda", f"{st.session_state.score} / {st.session_state.total_questions}")

# Paparkan sifir yang dikesan lemah oleh AI
weak_list = [f"Sifir {k}" for k, v in st.session_state.weak_tables.items() if v > 1]
if weak_list:
    col2.warning(f"⚠️ Fokus AI semasa: {', '.join(weak_list)}")
else:
    col2.success("🥇 Prestasi mantap! Tiada kelemahan ketara dikesan buat masa ini.")

# Butang Reset
if st.button("Reset Permainan"):
    st.session_state.score = 0
    st.session_state.total_questions = 0
    st.session_state.weak_tables = {i: 0 for i in range(1, 13)}
    st.session_state.current_q = generate_question()
    st.rerun()
