# Format edit video stepper (terkini)

Rujukan tetap untuk setiap video baru. Kemas kini terakhir: selepas Task 27.

## Output
- 1080×1920 menegak, **60fps**, dibina dengan Hyperframes.
- **Saiz fail ≤70MB**: render dengan `scripts/render_70mb.sh` (bitrate ikut durasi; kalau masih lebih, encode semula 2-pass, audio tak disentuh).
- **Tiada muzik latar.**

- **Mulai Task 28 (Format B): ikut kualiti video asal** — render CRF 14, 60fps, tiada had 70MB (~15–21 Mbps, setara footage 12.7–16.4 Mbps).
- **CTA Format B (mulai Task 28): pill kuning sahaja** "CHECKOUT DI BEG KUNING" (47px, ikon beg) di **bawah kiri** (y≈1430px, x=40px) + anak panah kuning ke bawah; tiada kad putih.
- Infografik Format B (jadual kalori, rajah otot, graf afterburn) pada **90%**.

## Bunyi
- **Voiceover asal tidak diubah** (volume 100%, tiada potongan).
- **Bunyi asal footage: setiap klip diselaraskan ke −57 LUFS**, atau 27 dB di bawah VO kalau VO bukan sekitar −30 LUFS.
  - Klip yang kuat diperlahankan; klip yang perlahan dikuatkan, **had +12 dB**.
  - Dikira automatik oleh `scripts/footage_gain.py` (ukur segmen yang digunakan sahaja).
- Footage yang bunyinya ada muzik dimatikan: `lv_0_20250521120347`, `video_20260531_203850`.
- Sound effect disintesis sendiri (whoosh, swoosh, pop, ding, impact, cha-ching, zap, riser, tick), volume rendah di bawah VO (0.15 × nilai asas).

## Potongan
- **Maksimum 10 klip.** Intro satu shot sahaja, jangan tukar laju.
- Setiap klip: zoom masuk ringkas (1.18→1.04) + push perlahan; kilatan putih pada setiap potongan.
- Babak fitur guna **footage sebenar** (pasang bateri counter, tekan counter, timbang stepper 5.90kg).
- Bila diminta, **ubah shot** berbanding video sebelum ini.
- Bila diminta "terus mula dengan visual", frame pertama terus tunjuk grafik itu (tiada intro).

## Saiz tulisan (mulai Task 14)
| Tulisan | Saiz |
|---|---|
| Headline | **100px** |
| Sub-headline / pelekat save | **47px** |
| Caption | **40px** (stroke hitam ~3–4px), kedudukan **y = 1450px** (mulai Task 20) |
| Nombor heart rate | **64px** |
| Chip, nama warna, label zon | **19px** |

**Tulisan paling besar 100px sahaja** — tiada tulisan lain (nombor, kalendar, kad CTA, dll.) melebihi 100px. Tulisan lain yang tak disenaraikan kekal saiz sedia ada jika ≤100px.
Saiz lama (Task 4–13): headline 150px, sub headline 70px, caption 65px → 60px.

## Teks & caption
- Font: **Anton** (headline/caption), **Montserrat** 800/900 (label/pill).
- Caption: huruf besar, 2–3 perkataan setiap paparan, perkataan aktif jadi **kuning**, kata kunci jadi **hijau neon**, di tengah, **y = 1450px** dari atas (dulu 1150px).
- **Jangan bertindih:** kalau grafik dah tunjuk klausa yang sama, caption untuk klausa itu disembunyikan (ikut klausa penuh; sembunyi jika ≥1/3 perkataan utama ada dalam grafik).
- Ejaan tetap: **gelebeh**, **beg kuning**, **raya**, **briskwalk**.
- Hook: headline besar + sub-headline atas blok berwarna, dengan bunyi impact + gegar skrin.

## Warna
- Pink `#ff2e7e`, hijau neon `#c6ff00`, kuning `#ffd400`, merah `#ff3b30`, oren `#ff8a00`, putih, hitam.

## Grafik & overlay
- Pill ✓ dengan ikon, sticker condong, cop merah, tag harga kuning, lencana nombor ①②③, kad CTA putih + pill beg kuning + anak panah.
- Jadual/senarai: baris keluar **satu demi satu** (cth. jadual berat badan vs kalori 50kg → 100kg).
- Ilustrasi SVG dilukis sendiri bila folder tiada gambar (kalendar 2027, muscle, rajah otot depan/belakang, tapak kaki, api, kasut, dumbbell, meter laju, ikon repost, dll.).
- Overlay: vignette + bar progres pink→hijau di atas.
- **Tiada nombor atau data palsu.** Angka hanya dari VO, brief atau footage; anggaran ditanda "*Anggaran".

## Format B — nota Task 33–34
- Klip baru dalam folder Drive (Task 33): f20 = video_20260531_203357 (close-up kaki stepper di luar), f21 = video_20260602_171954 (badan penuh stepper di luar, tali) — dimute (ada muzik).
- CTA tanpa "beg kuning" dalam brief → **kad putih** (soalan pink + headline), cth. Task 34 "NAK HENSEM TIME RAYA NANTI? / START STEPPER SEKARANG!" + hiasan raya (ketupat).
- Task 34: pengguna minta tulisan dikecilkan 10% dua kali (×0.81, maks 81px) dan infografik 80%. Kalau pengguna ulang permintaan ini, jadikan saiz baru standard Format B.

## Dua jenis video
- **A. Ada voiceover:** transkrip → **draf caption dihantar untuk disemak, tunggu "ok"** → grafik ikut masa VO.
- **B. Tiada voiceover (ikut brief):** Hook / Mini hook / Education / USP / CTA sebagai teks motion graphics; setiap mesej ≥2.5–3 saat (atau ikut durasi yang diminta).

## Aliran kerja
1. Muat turun VO + footage dari Drive (folder "Anyone with the link").
2. Transkrip (Whisper large-v3, Bahasa Melayu); semak footage (contact sheet, bunyi, kesan muzik).
3. Jenis A: hantar draf caption, tunggu "ok". Kalau brief tak jelas (cth. bilangan level), tanya dulu.
4. Pilih ≤10 klip; bina, lint, snapshot setiap babak dan semak visual.
5. Render dengan `scripts/render_70mb.sh`; semak VO masih selari dan **frame akhir setiap blok grafik (terutama CTA)** sebelum hantar.

## Format C — Video siap, overlay sahaja (Task 20–31)
- Video & audio asal tidak diubah (tiada potongan, zoom, vignette, caption). Tambah headline hook, pills, motion graphics, SFX sahaja.
- Saiz: headline 75px, sub-headline 40px, pills 35px, chip 30px. Pills di y=300px (bertindan 380/460px), ikut masa VO.
- SFX jauh lebih perlahan daripada audio asal (~24–26 dB di bawah).
- Kualiti asal: H.264 CRF 14 (~22–25 Mbps), 60fps, tiada had 70MB.
- Hantar contoh gambar sebelum render; video final dinaik ke GitHub (Git LFS, folder final/) dan link muat turun diberi.
- Mulai Task 24: pills 30px di y=480px (bertindan 552/624px); tiada SFX bila brief tak minta.
- **Mulai Task 26: infografik pada scene yang berkaitan.** Bila VO sebut topik yang ada infografik, papar infografik itu dan **jangan papar pills** dalam tempoh yang sama. Pills hanya untuk scene tanpa infografik.
  - Otot / total body workout / lengan sampai kaki → **rajah otot** (depan & belakang).
  - Kalori ikut berat / "10 minit bakar X kalori" → **jadual kalori** (baris satu per satu).
  - Stepper vs jogging / briskwalk → **kad perbandingan** (VS).
  - Digital counter → kad counter (✓STEPS ✓MASA ✓KALORI).
  - Harga promo → tag harga.
  - Saiz infografik ikut versi 90% (Task 18); tiada tulisan >68px dalam Format C (mulai Task 31; dulu 75px).
  - Kad counter: skrin tulis "STEPS" — tiada nombor palsu.
- **Mulai Task 31 — saiz tulisan Format C terkini (semua tulisan −10%, tulisan paling besar 68px):**

  | Tulisan | Saiz |
  |---|---|
  | Headline hook | **68px** |
  | Sub-headline | **36px** |
  | Pills & chip | **27px** |
  | Tajuk infografik | **40px** |
  | Tag harga ("MURAH!") | **68px** |
  | Tajuk kad counter ("DIGITAL COUNTER") | **58px** |
  | Cop ("RUGI TAK GRAB!") | **49px** |
  | Pill dalam infografik | **24px** |
  | Label kecil (DEPAN/BELAKANG, KARDIO/STEPPER, caption kecil) | saiz lama × 0.9 |

  - Pills kekal di y=480px (bertindan 552px), masa & kedudukan elemen tidak berubah.
  - Hook: chip ✗ "KESILAPAN…" → headline 2 baris (baris 1 hijau neon, baris 2 putih + gegar) → sub-headline atas blok pink.
  - Infografik baru Task 31: kad **KARDIO VS STEPPER** (kiri BINA STAMINA, kanan TRIM BUNCIT + RESISTANCE), **TOTAL BODY WORKOUT** (LENGAN/PERUT/PEHA + "BEKERJA SERENTAK"), **DIGITAL COUNTER** (JUMLAH STEPS, KALORI BURN), **HARGA TENGAH MURAH!** + cop.
  - **Mulai Task 32:** kad infografik pendek (cth. DIGITAL COUNTER) — background hitam **ikut lebar isi** (fit-content, padding ±30px kiri/kanan), bukan lebar penuh.
  - Penutup: 2 pills bertindan ("SERIUS NAK FIT…?" + "GRAB CEPAT DI BEG KUNING!" kuning).
- **Task 35 (permintaan pengguna):** semua tulisan Format C dikecilkan 10% lagi (headline 61px, sub 32px, pills 24px, tajuk infografik 36px), **hook diletak di tengah video** (menegak & melintang), dan **background semua tulisan opacity 50%** (pills, chip, sub-headline, tajuk, kad infografik, VS, tag harga, cop). Tulisan, border & ikon kekal 100%. Jika diulang, jadikan standard Format C.
- Brief terkini (Task 26–31): hanya headline hook + infografik/pills; motion graphics & SFX hanya bila diminta.
- Kuota Git LFS ±1GB: padam video lama dari final/ selepas dimuat turun (Task 20–26 dipadam selepas Task 27). Fail dipadam masih dikira dalam kuota storan (sejarah repo).
