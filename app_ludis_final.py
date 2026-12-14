import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(
    page_title="LUDIS v1.0 - Bappeda Kabupaten Luwu Utara",
    page_icon="🏛️",
    layout="wide"
)

st.title("🏛️ Luwu Utara Development Intelligence System (LUDIS)")
st.markdown("**Sistem Terpadu Analisis Ekonomi, Pemantauan RPJMD, dan Rekomendasi Kebijakan Anggaran — Bappeda Kabupaten Luwu Utara**")
st.divider()

with st.sidebar:
    st.header("⚙️ Kontrol Perencanaan")
    skenario_rpjmd = st.selectbox(
        "Skenario Proyeksi RPJMD (2026–2030):",
        ["Skenario Moderat (BAU)", "Skenario Optimis (Intervensi RPJMD)"]
    )
    st.markdown("---")
    st.subheader("📂 Integrasi Data OPD")
    file_opd = st.file_uploader("Unggah File Excel Realisasi OPD (.xlsx):", type=["xlsx"])
    if file_opd is not None:
        df_opd_custom = pd.read_excel(file_opd)
        st.success(f"Berhasil memuat {len(df_opd_custom)} baris data!")
    else:
        df_opd_custom = None
    st.markdown("---")
    st.info("🛡️ Prinsip Tata Kelola: Human-in-the-Loop. Seluruh angka simulasi dan draf AI wajib diverifikasi perencana.")

st.subheader("📌 Ringkasan Indikator Makro Wilayah (Tahun Dasar 2025 - Simulasi)")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Pertumbuhan Ekonomi", "5,20%", "+0,15% YoY")
c2.metric("Tingkat Kemiskinan", "11,95%", "-0,45% YoY", delta_color="inverse")
c3.metric("Indeks Pembangunan Manusia", "72,35", "+0,45 poin")
c4.metric("Sektor Basis Utama (LQ)", "Pertanian (1,98)", "Unggulan Daerah")

st.markdown("<br>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs([
    "📈 1. Monitoring & Proyeksi RPJMD",
    "🏭 2. Economic Intelligence (SLQ & DLQ)",
    "🗺️ 3. Data Center & Kewilayahan",
    "🤖 4. AI Policy & Budget Advisor (MCDA)"
])

with tab1:
    st.subheader(f"Tren Historis (2020–2025) & Proyeksi Target ({skenario_rpjmd})")
    tahun_hist = list(range(2020, 2026))
    miskin_hist = list((13.92, 13.59, 13.21, 12.88, 12.40, 11.95))
    tahun_proj = list(range(2025, 2031))
    if skenario_rpjmd == "Skenario Moderat (BAU)":
        miskin_proj = list((11.95, 11.56, 11.17, 10.78, 10.39, 10.00))
        ipm_proj = list((72.35, 72.80, 73.25, 73.70, 74.15, 74.60))
    else:
        miskin_proj = list((11.95, 11.41, 10.87, 10.33, 9.79, 9.25))
        ipm_proj = list((72.35, 72.88, 73.41, 73.94, 74.47, 75.00))

    col_kiri, col_kanan = st.columns([2, 1])
    with col_kiri:
        fig_rpjmd = go.Figure()
        fig_rpjmd.add_trace(go.Scatter(x=tahun_hist, y=miskin_hist, mode='lines+markers', name='Realisasi Historis', line=dict(color='#1f77b4', width=3)))
        fig_rpjmd.add_trace(go.Scatter(x=tahun_proj, y=miskin_proj, mode='lines+markers', name=skenario_rpjmd, line=dict(color='#2ca02c', width=3, dash='dash')))
        fig_rpjmd.update_layout(title="Proyeksi Penurunan Tingkat Kemiskinan (%)", xaxis_title="Tahun", yaxis_title="Persen (%)", template="plotly_white", height=380)
        st.plotly_chart(fig_rpjmd, use_container_width=True)

    with col_kanan:
        df_proj_rpjmd = pd.DataFrame({
            'Tahun': tahun_proj[1:],
            'Target_Kemiskinan_%': miskin_proj[1:],
            'Target_IPM': ipm_proj[1:]
        })
        st.write("**Matriks Target Proyeksi (2026–2030)**")
        st.dataframe(df_proj_rpjmd, use_container_width=True, hide_index=True)
        st.download_button(
            "⬇️ Unduh Proyeksi (CSV)",
            data=df_proj_rpjmd.to_csv(index=False).encode('utf-8'),
            file_name="Proyeksi_RPJMD_LuwuUtara.csv",
            mime="text/csv"
        )

with tab2:
    st.subheader("Pemetaan Sektor Unggulan & Daya Saing Wilayah (SLQ vs DLQ)")
    df_lq = pd.DataFrame({
        'Lapangan_Usaha': [
            'Pertanian, Kehutanan, dan Perikanan',
            'Industri Pengolahan',
            'Perdagangan Besar dan Eceran',
            'Konstruksi',
            'Transportasi dan Pergudangan',
            'Administrasi Pemerintahan'
        ],
        'SLQ_2025': list((1.98, 0.37, 0.72, 0.75, 0.64, 0.89)),
        'DLQ_2021_2025': list((1.01, 1.13, 1.03, 1.04, 1.03, 0.98)),
        'Tipologi_Sektor': [
            '1. Sektor Unggulan (SLQ>1, DLQ>1)',
            '2. Sektor Prospektif (Hilirisasi)',
            '2. Sektor Prospektif',
            '2. Sektor Prospektif',
            '2. Sektor Prospektif',
            '4. Sektor Tertinggal (SLQ<1, DLQ<1)'
        ]
    })
    fig_lq = px.bar(
        df_lq, x='SLQ_2025', y='Lapangan_Usaha', orientation='h',
        color='Tipologi_Sektor', text='SLQ_2025',
        title="Indeks Static Location Quotient (SLQ) Kabupaten Luwu Utara"
    )
    fig_lq.add_vline(x=1.0, line_dash="dash", line_color="red", annotation_text="Batas Basis (LQ = 1.0)")
    st.plotly_chart(fig_lq, use_container_width=True)
    st.dataframe(df_lq, use_container_width=True, hide_index=True)

with tab3:
    st.subheader("Evaluasi Cakupan Program Kemiskinan Ekstrem per Kecamatan")
    if df_opd_custom is not None:
        st.write("**Menampilkan Data Kustom dari File Excel OPD yang Diunggah:**")
        st.dataframe(df_opd_custom, use_container_width=True)
    else:
        df_kec = pd.DataFrame({
            'Kecamatan': ['Masamba', 'Baebunta', 'Sabbang', 'Malangke', 'Bone-Bone', 'Sukamaju'],
            'KK_Miskin_Ekstrem': list((450, 380, 310, 520, 290, 275)),
            'Bantuan_Tersalur_KK': list((400, 370, 295, 480, 285, 250))
        })
        df_kec['Cakupan_%'] = ((df_kec['Bantuan_Tersalur_KK'] / df_kec['KK_Miskin_Ekstrem']) * 100).round(2)
        df_kec = df_kec.sort_values(by='Cakupan_%', ascending=True)
        pilih_kec = st.multiselect("Filter Kecamatan:", options=df_kec['Kecamatan'], default=list(df_kec['Kecamatan']))
        st.dataframe(df_kec[df_kec['Kecamatan'].isin(pilih_kec)], use_container_width=True, hide_index=True)

with tab4:
    st.subheader("Simulasi Pembobotan Prioritas Anggaran (MCDA) & Generator Telaahan Staf")
    b1, b2, b3, b4 = st.columns(4)
    w_miskin = b1.slider("Bobot Kemiskinan (%)", 0, 100, 35)
    w_rpjmd = b2.slider("Bobot Sektor Basis/RPJMD (%)", 0, 100, 30)
    w_urgensi = b3.slider("Bobot Urgensi Wilayah (%)", 0, 100, 20)
    w_teknis = b4.slider("Bobot Kesiapan Teknis (%)", 0, 100, 15)

    total_bobot = w_miskin + w_rpjmd + w_urgensi + w_teknis
    if total_bobot != 100:
        st.warning(f"⚠️ Total bobot saat ini adalah **{total_bobot}%**. Idealnya total bobot berjumlah **100%**.")

    df_usulan = pd.DataFrame({
        'Nama_Program': [
            'Hilirisasi & Sertifikasi ISPO Sawit Rakyat (RAD-KSB)',
            'Rehabilitasi Tambak Ekonomi Biru Pesisir',
            'Sanitasi & Air Bersih Desa Kantong Kemiskinan Ekstrem',
            'Peningkatan Jalan Sentra Produksi Kakao',
            'Rehabilitasi Gedung Kantor & Sarana Rutin'
        ],
        'OPD': ['Dinas TPHP', 'Dinas Perikanan', 'Dinas PUPR / Dinkes', 'Dinas PUTR', 'Sekretariat'],
        'Pagu_Miliar': list((4.5, 3.2, 5.0, 6.8, 2.1)),
        'Skor_Kemiskinan': list((82, 85, 95, 78, 30)),
        'Skor_RPJMD': list((95, 88, 90, 85, 40)),
        'Skor_Urgensi': list((85, 80, 92, 88, 35)),
        'Skor_Teknis': list((90, 82, 85, 80, 95))
    })

    faktor = 100 if total_bobot == 0 else total_bobot
    df_usulan['Skor_MCDA'] = (
        (df_usulan['Skor_Kemiskinan'] * (w_miskin / faktor)) +
        (df_usulan['Skor_RPJMD'] * (w_rpjmd / faktor)) +
        (df_usulan['Skor_Urgensi'] * (w_urgensi / faktor)) +
        (df_usulan['Skor_Teknis'] * (w_teknis / faktor))
    ).round(2)

    df_rank = df_usulan.sort_values(by='Skor_MCDA', ascending=False).reset_index(drop=True)
    df_rank['Peringkat'] = df_rank.index + 1
    df_rank['Status_Pendanaan'] = np.where(df_rank['Skor_MCDA'] >= 80, 'PRIORITAS UTAMA', np.where(df_rank['Skor_MCDA'] >= 70, 'PENDUKUNG', 'DITUNDA / EFISIENSI'))

    st.dataframe(df_rank[['Peringkat', 'Nama_Program', 'OPD', 'Pagu_Miliar', 'Skor_MCDA', 'Status_Pendanaan']], use_container_width=True, hide_index=True)

    top1 = df_rank.iloc[0]
    top2 = df_rank.iloc[1]
    pagu_utama = df_rank[df_rank['Skor_MCDA'] >= 80]['Pagu_Miliar'].sum()

    narasi_telaahan = f"""DRAF TELAAHAN STAF PERENCANAAN & PENGANGGARAN (LUDIS AI ADVISOR)
Kepada Yth. : Kepala Bappeda Kabupaten Luwu Utara
Perihal     : Rekomendasi Prioritas Alokasi Anggaran RKPD (Berbasis Pembobotan MCDA)

1. DASAR PEMBOBOTAN KEBIJAKAN
Penilaian dilakukan terhadap {len(df_rank)} usulan program strategis menggunakan komposisi bobot: Penanggulangan Kemiskinan ({w_miskin}%), Keselarasan Sektor Basis RPJMD ({w_rpjmd}%), Urgensi Wilayah ({w_urgensi}%), dan Kesiapan Teknis ({w_teknis}%).

2. HASIL PRIORITISASI UTAMA
- Peringkat 1 (Skor {top1['Skor_MCDA']}): "{top1['Nama_Program']}" ({top1['OPD']}) — Pagu Rp {top1['Pagu_Miliar']} Miliar.
- Peringkat 2 (Skor {top2['Skor_MCDA']}): "{top2['Nama_Program']}" ({top2['OPD']}) — Pagu Rp {top2['Pagu_Miliar']} Miliar.
- Total alokasi untuk program kategori PRIORITAS UTAMA (Skor >= 80) mencapai Rp {pagu_utama:.2f} Miliar.

3. REKOMENDASI TINDAK LANJUT
Menyarankan TAPD memprioritaskan pendanaan penuh pada program peringkat teratas dan merasionalisasi kegiatan bersifat rutin guna menjaga efektivitas fiskal daerah.
[Catatan: Draf otomatis wajib diverifikasi perencana sebelum pengesahan.]"""

    st.subheader("📝 Draf Otomatis Telaahan Staf")
    st.text_area("Salin atau edit draf rekomendasi di bawah ini:", value=narasi_telaahan, height=260)
    st.download_button("⬇️ Unduh Draf Telaahan Staf (.txt)", data=narasi_telaahan.encode('utf-8'), file_name="Telaahan_Staf_LUDIS.txt", mime="text/plain")
