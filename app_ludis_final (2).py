import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(page_title="LUDIS v1.1 - Bappeda Kab. Luwu Utara", page_icon="🏛️", layout="wide")

st.title("🏛️ Luwu Utara Development Intelligence System (LUDIS)")
st.markdown("**Sistem Terpadu Analisis Ekonomi, Pemantauan RPJMD, dan Rekomendasi Kebijakan Anggaran — Bappeda Kabupaten Luwu Utara**")
st.caption("Sumber Data Makro: Rilis Resmi Badan Pusat Statistik (BPS) Kabupaten Luwu Utara (2021–2026)")
st.divider()

with st.sidebar:
    st.header("⚙️ Kontrol Perencanaan")
    skenario_rpjmd = st.selectbox("Skenario Proyeksi RPJMD (2027–2030):", ["Skenario Moderat (BAU)", "Skenario Optimis (Intervensi RPJMD)"])
    st.markdown("---")
    st.subheader("📂 Integrasi Data OPD")
    file_opd = st.file_uploader("Unggah File Excel Realisasi OPD (.xlsx):", type=["xlsx"])
    df_opd_custom = pd.read_excel(file_opd) if file_opd is not None else None
    if df_opd_custom is not None:
        st.success(f"Berhasil memuat {len(df_opd_custom)} baris data!")
    st.markdown("---")
    st.info("🛡️ Prinsip Tata Kelola: Human-in-the-Loop. Data makro mengacu pada rilis resmi BPS Kab. Luwu Utara.")

st.subheader("📌 Capaian Indikator Kinerja Utama (Data Resmi BPS Kab. Luwu Utara)")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Pertumbuhan Ekonomi (2025)", "6,17%", "PDRB ADHK Rp10,33 T")
c2.metric("Tingkat Kemiskinan (2026)", "10,61%", "-0,13% poin (vs 2025: 10,74%)", delta_color="inverse")
c3.metric("Indeks Pembangunan Manusia (2025)", "74,81", "+0,77 poin (vs 2024: 74,04)")
c4.metric("Tingkat Pengangguran Terbuka (2026)", "2,28%", "+0,04% poin (vs 2025: 2,24%)", delta_color="inverse")
st.markdown("<br>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs([
    "📈 1. Monitoring & Proyeksi RPJMD",
    "🏭 2. Economic Intelligence (SLQ & DLQ)",
    "🗺️ 3. Data Center & Kewilayahan",
    "🤖 4. AI Policy & Budget Advisor (MCDA)"
])

with tab1:
    st.subheader(f"Tren Historis BPS (2021–2026) & Proyeksi Target ({skenario_rpjmd})")
    tahun_hist = list(range(2021, 2027))
    miskin_hist = list((13.59, 13.21, 12.88, 11.24, 10.74, 10.61))
    tahun_proj = list(range(2026, 2031))
    if skenario_rpjmd == "Skenario Moderat (BAU)":
        miskin_proj = list((10.61, 10.25, 9.90, 9.55, 9.20))
        ipm_proj = list((75.45, 76.10, 76.75, 77.40, 78.05))
    else:
        miskin_proj = list((10.61, 10.05, 9.50, 8.95, 8.40))
        ipm_proj = list((75.55, 76.30, 77.05, 77.80, 78.55))

    col_kiri, col_kanan = st.columns([2, 1])
    with col_kiri:
        fig_rpjmd = go.Figure()
        fig_rpjmd.add_trace(go.Scatter(x=tahun_hist, y=miskin_hist, mode='lines+markers+text', text=miskin_hist, textposition='top center', name='Realisasi Resmi BPS (2021–2026)', line=dict(color='#1f77b4', width=3)))
        fig_rpjmd.add_trace(go.Scatter(x=tahun_proj, y=miskin_proj, mode='lines+markers+text', text=miskin_proj, textposition='bottom center', name=skenario_rpjmd, line=dict(color='#2ca02c', width=3, dash='dash')))
        fig_rpjmd.update_layout(title="Realisasi & Proyeksi Tingkat Kemiskinan Kab. Luwu Utara (%)", xaxis_title="Tahun", yaxis_title="Persen (%)", yaxis=dict(range=[7.5, 14.8]), template="plotly_white", height=400)
        st.plotly_chart(fig_rpjmd, use_container_width=True)
    with col_kanan:
        df_proj_rpjmd = pd.DataFrame({'Tahun': tahun_proj[1:], 'Target_Kemiskinan_%': miskin_proj[1:], 'Proyeksi_IPM': ipm_proj[1:]})
        st.write("**Matriks Target Proyeksi (2027–2030)**")
        st.dataframe(df_proj_rpjmd, use_container_width=True, hide_index=True)
        st.download_button("⬇️ Unduh Proyeksi (CSV)", data=df_proj_rpjmd.to_csv(index=False).encode('utf-8'), file_name="Proyeksi_RPJMD_LuwuUtara_Resmi.csv", mime="text/csv")

with tab2:
    st.subheader("Pemetaan Sektor Unggulan & Daya Saing Lapangan Usaha (PDRB 2025)")
    df_lq = pd.DataFrame({
        'Lapangan_Usaha': ['Pertanian, Kehutanan, dan Perikanan', 'Konstruksi', 'Jasa Keuangan dan Asuransi', 'Perdagangan Besar dan Eceran', 'Industri Pengolahan', 'Administrasi Pemerintahan'],
        'Pertumbuhan_2025_%': list((5.42, 13.47, 16.41, 5.85, 6.10, 4.90)),
        'SLQ_2025': list((2.05, 0.88, 0.65, 0.74, 0.39, 0.91)),
        'DLQ_2024_2025': list((1.01, 1.15, 1.18, 1.02, 1.05, 0.98)),
        'Tipologi_Sektor': ['1. Sektor Unggulan (Basis Utama >50% PDRB)', '2. Sektor Prospektif (Tumbuh Cepat)', '2. Sektor Prospektif (Tumbuh Cepat)', '2. Sektor Prospektif', '2. Sektor Prospektif (Hilirisasi)', '4. Sektor Pendukung']
    })
    fig_lq = px.bar(df_lq, x='SLQ_2025', y='Lapangan_Usaha', orientation='h', color='Tipologi_Sektor', text='SLQ_2025', title="Indeks Static Location Quotient (SLQ) Kabupaten Luwu Utara")
    fig_lq.add_vline(x=1.0, line_dash="dash", line_color="red", annotation_text="Batas Basis (LQ = 1.0)")
    st.plotly_chart(fig_lq, use_container_width=True)
    st.dataframe(df_lq, use_container_width=True, hide_index=True)

with tab3:
    st.subheader("Data Kemiskinan & Kemiskinan Ekstrem (Target 1,13% BPS 2025)")
    if df_opd_custom is not None:
        st.dataframe(df_opd_custom, use_container_width=True)
    else:
        df_kec = pd.DataFrame({
            'Kecamatan': ['Masamba', 'Baebunta', 'Sabbang', 'Malangke', 'Bone-Bone', 'Sukamaju', 'Mappedeceng', 'Tanalili'],
            'Target_Intervensi_KK': list((420, 360, 295, 490, 275, 260, 240, 285)),
            'Realisasi_Bantuan_KK': list((395, 350, 280, 455, 268, 245, 225, 265))
        })
        df_kec['Cakupan_%'] = ((df_kec['Realisasi_Bantuan_KK'] / df_kec['Target_Intervensi_KK']) * 100).round(2)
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
            'Rehabilitasi Tambak Ekonomi Biru Pesisir & Penguatan IKAL',
            'Sanitasi & Air Bersih Desa Kantong Kemiskinan Ekstrem',
            'Peningkatan Jalan Sentra Produksi Kakao & Pertanian',
            'Rehabilitasi Gedung Kantor & Sarana Rutin'
        ],
        'OPD': ['Dinas TPHP', 'Dinas Perikanan', 'Dinas PUPR / Dinkes', 'Dinas PUTR', 'Sekretariat'],
        'Pagu_Miliar': list((4.5, 3.2, 5.0, 6.8, 2.1)),
        'Skor_Kemiskinan': list((84, 86, 96, 80, 30)),
        'Skor_RPJMD': list((95, 88, 90, 86, 40)),
        'Skor_Urgensi': list((85, 82, 93, 88, 35)),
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
Perihal     : Rekomendasi Prioritas Alokasi Anggaran RKPD (Berbasis Data BPS & Pembobotan MCDA)

1. KONDISI MAKRO DAERAH (RILIS RESMI BPS)
Pertumbuhan ekonomi Kabupaten Luwu Utara tahun 2025 mencapai 6,17% (PDRB ADHK Rp10,33 Triliun), IPM meningkat menjadi 74,81, tingkat kemiskinan ekstrem turun menjadi 1,13% (2025), dan tingkat kemiskinan umum turun menjadi 10,61% (2026).

2. HASIL PRIORITISASI PROGRAM (PEMBOBOTAN MCDA)
Berdasarkan komposisi bobot Penanggulangan Kemiskinan ({w_miskin}%), Keselarasan Sektor Basis RPJMD ({w_rpjmd}%), Urgensi Wilayah ({w_urgensi}%), dan Kesiapan Teknis ({w_teknis}%):
- Peringkat 1 (Skor {top1['Skor_MCDA']}): "{top1['Nama_Program']}" ({top1['OPD']}) — Pagu Rp {top1['Pagu_Miliar']} Miliar.
- Peringkat 2 (Skor {top2['Skor_MCDA']}): "{top2['Nama_Program']}" ({top2['OPD']}) — Pagu Rp {top2['Pagu_Miliar']} Miliar.
- Total alokasi kategori PRIORITAS UTAMA (Skor >= 80) sebesar Rp {pagu_utama:.2f} Miliar.

3. REKOMENDASI TINDAK LANJUT
Menyarankan TAPD memprioritaskan pendanaan penuh pada program peringkat teratas untuk mempertahankan tren penurunan kemiskinan dan mendorong hilirisasi sektor basis.
[Catatan: Draf otomatis wajib diverifikasi perencana sebelum pengesahan.]"""

    st.subheader("📝 Draf Otomatis Telaahan Staf")
    st.text_area("Salin atau edit draf rekomendasi di bawah ini:", value=narasi_telaahan, height=280)
    st.download_button("⬇️ Unduh Draf Telaahan Staf (.txt)", data=narasi_telaahan.encode('utf-8'), file_name="Telaahan_Staf_LUDIS_Resmi.txt", mime="text/plain")
