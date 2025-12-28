import streamlit as st

st.set_page_config(page_title="Quiz Python", page_icon="🐍")

# ======================
# SESSION STATE
# ======================
if "page" not in st.session_state:
    st.session_state.page = "login"

if "nama" not in st.session_state:
    st.session_state.nama = ""

if "submitted" not in st.session_state:
    st.session_state.submitted = False

# ======================
# HALAMAN LOGIN
# ======================
if st.session_state.page == "login":
    st.title("🧑‍🎓 Login Peserta Quiz")

    nama = st.text_input("Masukkan Nama")

    if st.button("▶ Mulai Quiz"):
        if nama.strip() == "":
            st.warning("⚠ Nama tidak boleh kosong")
        else:
            st.session_state.nama = nama
            st.session_state.page = "quiz"
            st.session_state.submitted = False
            st.rerun()

# ======================
# HALAMAN QUIZ
# ======================
elif st.session_state.page == "quiz":
    st.title("📝 Quiz Python Pilihan Ganda")
    st.write(f"Peserta: **{st.session_state.nama}**")

    questions = [
        {
            "question": "1. Fungsi utama dari print() adalah …",
            "options": [
                "Mengambil input",
                "Menampilkan output",
                "Menyimpan data",
                "Menghentikan program"
            ],
            "answer": "Menampilkan output"
        },
        {
            "question": "2. Tipe data untuk menyimpan teks adalah …",
            "options": ["int", "float", "str", "bool"],
            "answer": "str"
        },
        {
            "question": "3. Hasil dari 12 // 5 adalah …",
            "options": ["2.4", "3", "2", "Error"],
            "answer": "2"
        },
        {
            "question": "4. Simbol komentar dalam Python adalah …",
            "options": ["//", "--", "#", "/*"],
            "answer": "#"
        },
        {
            "question": "5. Penulisan variabel yang benar adalah …",
            "options": ["data-ku", "2data", "data ku", "data_ku"],
            "answer": "data_ku"
        }
    ]

    nilai_per_soal = 20

    # Inisialisasi jawaban
    for i in range(len(questions)):
        if f"jawaban_{i}" not in st.session_state:
            st.session_state[f"jawaban_{i}"] = None

    # TAMPILKAN SOAL (TIDAK ADA JAWABAN TERPILIH)
    for i, q in enumerate(questions):
        st.subheader(q["question"])
        st.radio(
            "Pilih jawaban:",
            q["options"],
            index=None,  # ← INI KUNCI UTAMA
            key=f"jawaban_{i}"
        )

    # ======================
    # SUBMIT
    # ======================
    if st.button("📊 Submit Jawaban"):
        skor = 0

        for i, q in enumerate(questions):
            if st.session_state[f"jawaban_{i}"] == q["answer"]:
                skor += nilai_per_soal

        st.session_state.submitted = True
        st.success(f"🎯 {st.session_state.nama}, skor kamu: **{skor} / 100**")

        if skor == 100:
            st.balloons()
            st.write("🏆 Nilai sempurna!")
        elif skor >= 60:
            st.write("👍 Bagus, lanjutkan belajar!")
        else:
            st.write("💪 Jangan menyerah, coba lagi!")

    if st.button("🔄 Kembali ke Login"):
        for i in range(len(questions)):
            st.session_state.pop(f"jawaban_{i}", None)
        st.session_state.page = "login"
        st.session_state.nama = ""
        st.rerun()
