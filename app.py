from pathlib import Path

import joblib
import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(
	page_title="Jaya Jaya Institut - Sistem Peringatan Dini",
	page_icon="🎓",
	layout="wide",
)


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "dropout_model.joblib"
DATA_PATH = BASE_DIR / "students_performance" / "data.csv"


@st.cache_resource
def load_artifact(path: Path):
	return joblib.load(path)


@st.cache_data
def load_data(path: Path) -> pd.DataFrame:
	return pd.read_csv(path, sep=";")


artifact = load_artifact(MODEL_PATH)
model = artifact["model"]
feature_columns = artifact["feature_columns"]

df = load_data(DATA_PATH)
dropout_rate = (df["Status"] == "Dropout").mean() * 100

st.title("🎓 Sistem Peringatan Dini Risiko Dropout")
st.caption(
	"Aplikasi ini membantu tim akademik memantau risiko dropout dan menentukan prioritas pendampingan mahasiswa."
)
st.info(
	"Catatan: hasil prediksi bersifat pendukung keputusan. Tetap kombinasikan dengan observasi dosen wali dan data non-akademik."
)

tab_prediksi, tab_dashboard = st.tabs(["Prediksi Individu", "Dashboard Ringkas"])

with tab_prediksi:
	st.subheader("Form Profil Mahasiswa")
	st.caption("Isi data berikut, lalu klik tombol analisis untuk melihat estimasi risiko dropout.")

	col1, col2, col3 = st.columns(3)

	with col1:
		age = st.number_input("Usia saat masuk", min_value=15, max_value=70, value=20)
		admission_grade = st.number_input(
			"Nilai masuk (0-200)", min_value=0.0, max_value=200.0, value=125.0
		)
		prev_grade = st.number_input(
			"Nilai pendidikan sebelumnya (0-200)", min_value=0.0, max_value=200.0, value=130.0
		)
		application_order = st.slider("Urutan pilihan saat daftar", min_value=0, max_value=9, value=1)

	with col2:
		debtor = st.selectbox(
			"Memiliki tunggakan", options=[0, 1], format_func=lambda x: "Ya" if x else "Tidak"
		)
		tuition_up_to_date = st.selectbox(
			"Pembayaran biaya kuliah lancar",
			options=[1, 0],
			format_func=lambda x: "Ya" if x else "Tidak",
		)
		scholarship = st.selectbox(
			"Penerima beasiswa", options=[0, 1], format_func=lambda x: "Ya" if x else "Tidak"
		)
		gender = st.selectbox(
			"Jenis kelamin",
			options=[0, 1],
			format_func=lambda x: "Perempuan" if x == 0 else "Laki-laki",
		)

	with col3:
		sem1_approved = st.number_input(
			"Mata kuliah lulus semester 1", min_value=0, max_value=26, value=5
		)
		sem1_grade = st.number_input(
			"Rata-rata nilai semester 1 (0-20)", min_value=0.0, max_value=20.0, value=12.0
		)
		sem2_approved = st.number_input(
			"Mata kuliah lulus semester 2", min_value=0, max_value=26, value=5
		)
		sem2_grade = st.number_input(
			"Rata-rata nilai semester 2 (0-20)", min_value=0.0, max_value=20.0, value=12.0
		)
		sem2_eval = st.number_input(
			"Jumlah evaluasi semester 2", min_value=0, max_value=45, value=8
		)

	input_df = pd.DataFrame(
		[
			{
				"Age_at_enrollment": age,
				"Admission_grade": admission_grade,
				"Previous_qualification_grade": prev_grade,
				"Debtor": debtor,
				"Tuition_fees_up_to_date": tuition_up_to_date,
				"Scholarship_holder": scholarship,
				"Gender": gender,
				"Application_order": application_order,
				"Curricular_units_1st_sem_approved": sem1_approved,
				"Curricular_units_1st_sem_grade": sem1_grade,
				"Curricular_units_2nd_sem_approved": sem2_approved,
				"Curricular_units_2nd_sem_grade": sem2_grade,
				"Curricular_units_2nd_sem_evaluations": sem2_eval,
			}
		]
	)
	input_df = input_df[feature_columns]

	if st.button("Analisis Risiko", type="primary", use_container_width=True):
		dropout_probability = float(model.predict_proba(input_df)[0, 1])
		risk_percent = dropout_probability * 100

		if risk_percent >= 70:
			risk_label = "Risiko Tinggi"
			st.error(f"Perkiraan risiko dropout: {risk_percent:.2f}% ({risk_label})")
		elif risk_percent >= 40:
			risk_label = "Risiko Sedang"
			st.warning(f"Perkiraan risiko dropout: {risk_percent:.2f}% ({risk_label})")
		else:
			risk_label = "Risiko Rendah"
			st.success(f"Perkiraan risiko dropout: {risk_percent:.2f}% ({risk_label})")

		st.write("Saran tindak lanjut:")
		if risk_percent >= 70:
			st.markdown(
				"- Jadwalkan pertemuan dengan dosen wali paling lambat minggu ini.\n"
				"- Cek kendala akademik utama per mata kuliah, lalu tentukan rencana perbaikan 2-4 minggu.\n"
				"- Koordinasikan dukungan finansial jika ditemukan isu pembayaran."
			)
		elif risk_percent >= 40:
			st.markdown(
				"- Pantau kehadiran dan progres tugas setiap dua minggu.\n"
				"- Arahkan ke kelas penguatan untuk mata kuliah dengan nilai terendah."
			)
		else:
			st.markdown("- Lanjutkan pemantauan rutin bulanan dan pertahankan pola belajar yang sudah baik.")

with tab_dashboard:
	st.subheader("Ringkasan Kondisi Mahasiswa")
	metric1, metric2, metric3 = st.columns(3)
	metric1.metric("Total Siswa", f"{len(df):,}")
	metric2.metric("Persentase Dropout", f"{dropout_rate:.2f}%")
	metric3.metric("Rata-rata Nilai Masuk", f"{df['Admission_grade'].mean():.2f}")

	vis_col1, vis_col2 = st.columns(2)

	with vis_col1:
		status_count = df["Status"].value_counts().rename_axis("Status").reset_index(name="Jumlah")
		fig_status = px.bar(
			status_count,
			x="Status",
			y="Jumlah",
			color="Status",
			title="Distribusi Status Mahasiswa",
			text_auto=True,
		)
		st.plotly_chart(fig_status, use_container_width=True)

	with vis_col2:
		fig_debtor = px.histogram(
			df,
			x="Debtor",
			color="Status",
			barmode="group",
			title="Status Berdasarkan Kondisi Debtor",
			category_orders={"Debtor": [0, 1]},
		)
		fig_debtor.update_xaxes(tickvals=[0, 1], ticktext=["Tidak", "Ya"])
		st.plotly_chart(fig_debtor, use_container_width=True)

	vis_col3, vis_col4 = st.columns(2)

	with vis_col3:
		fig_sem2 = px.box(
			df,
			x="Status",
			y="Curricular_units_2nd_sem_grade",
			color="Status",
			title="Perbandingan Nilai Semester 2 per Status",
		)
		st.plotly_chart(fig_sem2, use_container_width=True)

	with vis_col4:
		fig_tuition = px.histogram(
			df,
			x="Tuition_fees_up_to_date",
			color="Status",
			barmode="group",
			title="Status Berdasarkan Pembayaran Uang Kuliah",
			category_orders={"Tuition_fees_up_to_date": [0, 1]},
		)
		fig_tuition.update_xaxes(tickvals=[0, 1], ticktext=["Belum", "Sudah"])
		st.plotly_chart(fig_tuition, use_container_width=True)

st.divider()
st.caption(
	"Model dilatih menggunakan dataset Students' Performance (UCI). Hasil prediksi dipakai sebagai bahan pertimbangan, bukan satu-satunya dasar keputusan."
)
