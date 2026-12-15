with tab4:
    st.subheader("Simulasi Pembobotan Prioritas Anggaran (MCDA) & Generator Telaahan Staf")
    b1, b2, b3, b4 = st.columns(4)
    w_miskin = b1.slider("Bobot Kemiskinan (%)", 0, 100, 35)
    w_rpjmd = b2.slider("Bobot Sektor Basis/RPJMD (%)", 0, 100, 30)
    w_urgensi = b3.slider("Bobot Urgensi Wilayah (%)", 0, 100, 20)
    w_teknis = b4.slider("Bobot Kesiapan Teknis (%)", 0, 100, 15)

    total_bobot = w_miskin + w_rpjmd + w_urgensi + w_teknis
    if total_bobot != 100:
        st.warning(f"Total bobot saat ini adalah {total_bobot}%. Idealnya total bobot berjumlah 100%.")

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

    st.subheader("Draf Otomatis Telaahan Staf")
    st.text_area("Salin atau edit draf rekomendasi di bawah ini:", value=narasi_telaahan, height=280)
    st.download_button("Unduh Draf Telaahan Staf (.txt)", data=narasi_telaahan.encode('utf-8'), file_name="Telaahan_Staf_LUDIS_Resmi.txt", mime="text/plain")
