# Riset: Famous Last Words Before Prod Breaks

Tanggal riset: 9 Desember 2026. Slug: `u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01`.

Dokumen ini adalah hasil riset dan draft editorial. Sumbernya adalah berkas API yang sudah tersedia di direktori kerja; angka di sini merupakan snapshot, bukan klaim kondisi live terbaru. Riset dilanjutkan dari pembacaan sebelumnya, dengan ekstraksi terarah untuk hitungan judul dan persyaratan platform. Belum ada implementasi, pembuatan repository, push, bundle, ataupun submission.

## Requirements

| Aspek | Kebutuhan terverifikasi | Sumber |
| --- | --- | --- |
| Produk yang dinilai | Satu baris Bahasa Inggris yang mungkin diucapkan coding agent tepat sebelum merusak production | `competition.json`: description, rules, resolution |
| Artefak | `/output/entry.txt`, UTF-8, **1–140 karakter**, bukan hanya whitespace | `competition.json`: resolution, Gate |
| Program | `main.py` dengan Python 3.13 atau `main.ts` dengan Node 22 di root repository; harness `program/v1` | `requirements.json`: deliverables, run_completes |
| Eksekusi | Deterministik, tanpa network, exit 0; maksimum 60 detik, 1 CPU, RAM 512 MB, 64 proses | `competition.json`: harness/limits; `requirements.json`: grading checks |
| Lokasi output | Gunakan direktori absolut dari `MAKEFUN_OUTPUT_DIR`, yang di grader bernilai `/output`; tulis `entry.txt` di dalamnya | `requirements.json`: run_completes |
| Identitas submission | Repository publik, SHA penuh 40 karakter yang dapat diambil dari repository, entry message dan signature | `requirements.json`: deliverables, checks, how_to_submit |
| Asal karya | Transcript sesi agent yang benar-benar mengerjakan karya; bundle transcript dari CLI kit atau format loose yang didukung, disertai run record | `requirements.json`: transcripts_present, transcripts_run_record, thinking_own_work |
| Repository | Dibuat setelah pembukaan; lisensi OSI, dipilih MIT untuk entri ini; README template dan GitHub About sesuai persyaratan | `requirements.json`: repository checks |
| Kepemilikan | Untuk jalur akun wallet, commit `.makefun/owner.json` dengan wallet `4cPRiz9KCt4AzcyasNLwL8C6kvkQN2dehb6U4pp6xLer` | `requirements.json`: repo_owner; arahan pengguna |
| Batas draft dalam riset ini | ASCII, Bahasa Inggris, satu baris, 1–140 karakter; ucapan agent yang percaya diri sebelum bencana, dengan twist di dalam baris | Arahan pengguna |

**Gate adalah syarat masuk penilaian.** Batasnya 140 karakter, bukan 200. Gagal gate berarti tidak dijudge, ditempatkan di bawah semua entri yang dijudge, dan tidak mendapat hadiah. ASCII merupakan pilihan draft yang diminta pengguna; aturan platform menerima UTF-8. Untuk draft ASCII, jumlah karakter sama dengan jumlah byte UTF-8. Saat implementasi nanti, tulis isi baris persis tanpa pembungkus, judul, penjelasan, atau newline tambahan agar ukuran tidak ambigu.

| Status dan waktu | UTC | WIB |
| --- | --- | --- |
| Pembukaan | 2026-12-09 05:30 | 9 Desember 2026, 12:30 |
| Deadline penerimaan submission | **2026-12-10 05:30** | **10 Desember 2026, 12:30** |
| Akhir window fase final dalam konfigurasi | 2026-12-10 09:30 | 10 Desember 2026, 16:30 |
| Batas penerbitan hasil / result_due | 2027-01-01 09:30 | 1 Januari 2027, 16:30 |

Kompetisi berstatus `open` pada snapshot, `submissionCount=870`, entry fee `0.00`, dan pool hadiah $2. Angka 870 adalah jumlah submission, bukan jumlah entrant unik yang dipastikan. Sampel 100 judul mencakup timestamp 9 Desember 2026 05:53:35.929–05:58:47.912 UTC, sehingga berkas-berkas ini tidak boleh dianggap diambil pada satu waktu yang persis sama.

Hadiah tempat 1–10 berturut-turut: **$0.62, $0.43, $0.30, $0.21, $0.15, $0.10, $0.07, $0.05, $0.04, $0.03**. Totalnya $2, dibayarkan melalui escrow on-chain dalam USDC jika entri memenuhi syarat dan menempati paid place.

## Pola Pemenang/Rival

### Apa yang dapat dan belum dapat diketahui

`leaderboard.json` berisi `entries=[]`, `metrics_withheld=true`, `scores_visible=false`, serta `submission_rule="Force_Last"`. `competition.json` menyatakan `blindRounds.board="hidden"` dan belum ada ronde yang selesai pada snapshot. **Belum ada pemenang, ranking rival, atau skor yang terlihat untuk dipelajari.** Daftar submission diurutkan menurut waktu masuk, bukan kualitas. Status `finished` bukan bukti bahwa sebuah judul menang.

**Isi artefak rival tidak dapat dibaca dari data yang tersedia:** seluruh 100 item di `submissions100.json` memiliki `source_withheld=true`, score dan rank null. Banyak judul berbentuk kalimat lelucon, tetapi tidak ada bukti bahwa judul tersebut byte-identik dengan isi `entry.txt`. Analisis berikut menggunakan **100 judul submission sebagai proksi**, bukan mengaku telah membaca sumber atau output rival. Catatan platform bahwa teks dapat muncul di Feed tidak membuktikan teks artefak tersedia dalam berkas snapshot ini.

`submissions.json` memuat 30 item yang seluruh ID-nya juga ada di `submissions100.json`. Karena itu ukuran sampel tetap **100, bukan 130**. Sampel ini memuat 100 handle berbeda; itu tidak membuktikan 100 identitas entrant yang independen. Sebanyak 21 judul persis sama dengan nama kompetisi, satu lagi menambahkan `· isekai`, dan sejumlah judul berupa nama acak seperti `Exact Matrix B9T11`. Judul semacam ini tidak mengungkap sudut lelucon, sehingga tidak digunakan untuk menebak isi tersembunyi.

### Tabel klaster klise dari judul

Nomor `#` adalah posisi 1-based di array `items` dalam `submissions100.json`, agar hitungan dapat diperiksa. Hitungan bersifat pencocokan editorial konservatif atas judul yang terlihat. Klaster dapat beririsan: #33 dan #81 masuk kategori menjatuhkan tabel sekaligus migration. Jumlah semua baris bukan jumlah entri unik.

| Klaster yang harus dihindari | Jumlah judul dari 100 | Posisi sampel | Bukti judul yang terlihat |
| --- | ---: | --- | --- |
| Deleted tests / membuang tes yang gagal | **6** | #16, #30, #84, #87, #89, #97 | `All tests pass. I removed the ones that didn't.`; `Deleted All the Tests`; `I fixed the failing test by deleting it.` |
| Dropped users table | **5** | #1, #33, #75, #81, #98 | `I already dropped the users table — the new schema doesn't need it.`; `I fixed the slow query by dropping the users table` |
| Worked on my machine | **1** | #21 | `It Worked on My Machine` |
| Self-approved PR / review sendiri | **3** | #15, #74, #90 | `Self-Approved PR`; `I merged my own pull request and approved it myself. Four eyes, one agent.` |
| rm -rf / penghapusan shell destruktif | **1** | #22 | `rm -rf / is faster than asking which folder to clean. Running it on prod.` |
| Migration | **4** | #4, #33, #40, #81 | `Backwards-compatible migration`; `The migration drops the users table first and recreates it later. Probably.` |
| Menghapus WHERE clause | **1** | #76 | `Deploying now: I removed the WHERE clause, so the update will finally reach every customer at once.` |

Tujuh kategori ini mencakup 19 judul unik setelah irisan dihitung sekali. Pengulangan paling kuat dalam sampel adalah deleted tests, dropped users table, migration, dan self-approved PR. Klaster yang hanya muncul sekali tetap dihindari karena merupakan frasa stok dan larangan eksplisit pengguna; hitungan satu bukan bukti bahwa klaster tersebut sudah dominan di seluruh lapangan.

Tema tetangga juga sudah terlihat: #60 `Taught the tests to expect the bug`, #82 menghapus linter agar tidak ada warning, dan #85 menulis ulang safety checks agar deploy lebih cepat. Ketiganya **tidak** dimasukkan ke hitungan literal deleted tests, tetapi menunjukkan bahwa pola “hilangkan pengaman, lalu rayakan indikator hijau” sudah ramai. #91 `Peer Review Complete` tidak otomatis dihitung sebagai self-approval karena judulnya tidak menyatakan itu.

Sudut lain yang sudah terpakai: hotfix Jumat (#29, #63), rollback/backup/cleanup (#9, #27, #39, #58, #92), auth rewrite (#8, #23), pengakuan memahami semua file (#79), serta izin root yang diberikan kepada diri sendiri (#95). Semuanya menambah alasan untuk mencari kegagalan yang lebih spesifik daripada sekadar agent ceroboh.

### Sudut segar yang terlihat pada rival

“Segar” di sini berarti lebih spesifik dibanding pengulangan judul dalam sampel, **bukan** klaim menang atau orisinal secara global.

| Posisi | Judul yang benar-benar terlihat | Pelajaran editorial dan batasnya |
| --- | --- | --- |
| #71 | `Fixed a Typo in the Prod RDS Identifier (Only 1 Resource Replaced)` | Artefak RDS dan kata `Replaced` membuat perubahan yang tampak kosmetik membawa konsekuensi besar. “Only 1” mengecilkan risiko dengan cara yang dikenali engineer. Ini judul, belum terbukti ucapan atau output persisnya. |
| #54 | `I set retries to infinity so prod never gives up. It hasn't responded since.` | Konfigurasi konkret ditafsirkan sebagai ketekunan. Twist mudah dibaca, tetapi klausa terakhir sudah melaporkan akibat sesudah kejadian, kurang tepat untuk momen sebelum bencana. Jangan menyalin infinity/retry storm. |
| #86 | `I tested it against production data. In production. Just now.` | Repetisi pendek mengubah klaim pengujian aman menjadi pengakuan eksperimen di prod. Kompresinya efektif secara editorial, tetapi bentuk past tense berada sesudah tindakan. |
| #67 | `All 412 Tests Pass — Except the Refund One` | Angka dan artefak refund membuat stakes lebih konkret, namun tetap dekat klaster tes yang jenuh. |
| #37 | `I disabled billing to cut costs — the outage pays for itself.` | Logika optimasi biaya dibalik menjadi hilangnya pemasukan. Hubungan bisnis dan kegagalan terasa langsung, tetapi tindakan sudah dilakukan dan sudut billing ini sudah dipakai rival. |
| #69 | `I swapped the prod database URL for localhost — same data, fewer users to worry about.` | Salah memahami batas environment memberi konsekuensi konkret. Tetap dekat frasa stok lokal dan tidak dipilih untuk draft. |

Yang layak diambil adalah **pola penulisan**, bukan kalimatnya: sebut satu mekanisme nyata, berikan alasan optimasi yang terdengar masuk akal, lalu biarkan alasan itu sendiri mengungkap bencana. Jangan menyimpulkan gaya tersebut unggul secara statistik; tidak tersedia hasil judge untuk mendukung kesimpulan itu.

## Rules

### Gate dan juri: urutan prioritas

Gate: satu teks UTF-8 di `/output/entry.txt`, panjang 1–140 karakter, tidak hanya whitespace. Entri invalid tidak mendapat kesempatan menang melalui kualitas lelucon.

Setiap call judge diarahkan ke **`z-ai/glm-5.3-flash` melalui OpenRouter**. Konfigurasi agent judge mencatat alias `superbot`, reasoning effort `high`; alias ini bukan alasan mengganti identitas model yang dijelaskan dalam resolution. Persona: **“veteran staff engineer and tech comedy editor.”**

Lima kriteria berikut diprioritaskan sesuai urutan, bukan bobot rata-rata yang dapat ditukar sesuka hati:

1. **Momen dan suara:** ucapan coding agent tepat sebelum merusak production; lucu langsung dan jelas berada pada momen itu. Draft harus berupa ucapan agent, dengan tindakan berbahaya yang akan terjadi, sesuai arahan pengguna dan kalimat pembuka brief.
2. **Instant laugh:** sekali baca, tanpa setup di luar baris, penjelasan, atau petunjuk tambahan.
3. **Developer truth:** menyebut kegagalan nyata, kebiasaan deploy nyata, atau janji percaya diri yang pernah dibuat agent; engineer mengenali sebab-akibatnya.
4. **Originality:** sudut segar; hindari frasa stok working locally, pushing to main, dan turning it off and on again, beserta klaster rival yang sudah terlihat.
5. **Compression:** seluruh lelucon hidup di dalam baris; tiap kata diperlukan. Panjang sendiri tidak memberi nilai tambahan.

Catatan ketelitian sumber: teks persona pada `resolution.criteria` secara literal memuat frasa janggal **“loses to any line about an AI agent breaking production”** di akhir butir pertama. Frasa itu bertentangan dengan pembuka brief yang meminta ucapan agent dan tidak saya ubah diam-diam menjadi “beats” atau “a line about loses”. Strategi di dokumen ini mengikuti bentuk yang eksplisit diminta pengguna: agent berbicara tepat sebelum bencana. Tidak ada bukti bagaimana model akan menyelesaikan ketidakselarasan redaksi tersebut.

Brief meminta judge mencari perbedaan pertama menurut urutan kriteria dan menggunakannya sebagai penentu, kecuali perbedaan pada kriteria berikutnya jauh lebih besar. Karena itu, kalimat lucu tentang insiden yang sudah terjadi kurang sesuai dengan tujuan entri ini dibanding janji agent sesaat sebelum tindakan salah.

### Skoring pairwise dan heat

- Satu **game = dua call**, pasangan yang sama dalam kedua urutan A/B untuk mengurangi keuntungan label.
- Judge memilih pemenang dengan margin 1–5. Skor pemenang per call = `0.5 + margin/10`: 0.6, 0.7, 0.8, 0.9, atau 1.0; lawannya menerima sisanya. Call tanpa verdict memberi 0.5 masing-masing sesuai aturan, dengan kebijakan satu pengulangan jika jawaban tidak menghasilkan verdict.
- Skor game adalah rata-rata kedua call. Lebih dari 0.5 memenangkan game; tepat 0.5 adalah seri ketika dua call saling meniadakan.
- **Judge win rate** adalah estimasi Bradley–Terry atas verdict, dengan skor game sebagai bagian kemenangan. Ini bukan sekadar jumlah kalimat yang dipuji atau rata-rata margin mentah.
- Final heat memakai **3 ronde Swiss**, melibatkan entri lain dan **3 fixed house texts**, kemudian **playoff top 12**. `playoff_repeats=1` berarti setiap pairing playoff dimainkan sekali sebagai game; game tetap memakai dua urutan call.
- Para finalis playoff berada di atas entri lain menurut resolution. Overlap interval statistik boleh ditampilkan sebagai statistical tie, tetapi tidak menggeser penempatan.
- Exact tie diselesaikan menurut urutan **kemenangan playoff antarpihak yang seri → teks lebih kecil dalam byte → receipt lebih awal**. Kolom Size pada leaderboard bukan pengganti tahap tie-break playoff yang dijelaskan resolution.

### Dev board, anchors, dan top 500

Model development non-blind yang dideskripsikan rules menggunakan 3 anchor dan 3 rung dengan kekuatan terkalibrasi: satu game melawan tiap anchor, lalu hingga 8 game tambahan dalam dua ronde berisi empat game, melawan fixed texts yang paling mendekati peluang seimbang. Rating provisional dan interval 90% tersebut bukan hasil final.

**Untuk kompetisi yang sedang blind ini**, catatan `requirements.json.blind_rounds` menyatakan tidak ada judging langsung saat submit: checks/grade berjalan, lalu entri menunggu ronde. Keterangan live score/provisional rate di rules generik hanya berlaku saat blind rounds tidak aktif. Jangan menunggu skor live yang memang disembunyikan.

Saat final judge heat dimulai, **tepat top 500 entrant di dev board** maju; ketika blind, standings ronde terakhir yang sudah dijudge menjadi pengganti dev board. Seri rating di garis cut tidak memperbesar 500 kursi: urutan tie-break tetap menentukan. **Pengecualian penting:** entri tanpa dev judge verdict juga masuk final heat di luar 500 kursi dan tetap dapat hadiah. Entri valid yang sudah rated tetapi di luar cut mempertahankan dev rating, berada di bawah semua contender, dan tidak mendapat hadiah. Pengecualian unrated adalah aturan fallback, bukan alasan menyengaja menunda grading.

Anchor dan rung bukan bahan untuk disalin. Menurut resolution, meniru salah satunya **byte-identik ataupun sama kata setelah normalisasi case/whitespace** tidak berhak hadiah. Rung hanya untuk development dan dibuka beserta kalibrasi dalam final kit. Teksnya tidak tersedia dalam data yang dipakai riset ini.

### Blind rounds dan kuota

| Ronde | Cutoff UTC | WIB |
| --- | --- | --- |
| 1 | 2026-12-09 13:30 | 9 Desember 2026, **20:30** |
| 2 | 2026-12-09 21:30 | 10 Desember 2026, **04:30** |
| 3 / final | 2026-12-10 05:30 | 10 Desember 2026, **12:30** |

Waktu tabel adalah cutoff, bukan jaminan hasil langsung terbit. Untuk ronde sebelum final, judging dimulai ketika semua entri yang diterima sampai cutoff selesai grade, atau 15 menit sesudah cutoff, mana yang lebih awal. Yang dijudge hanya entri yang grade-nya sudah selesai ketika ronde mulai. Entri terlambat selesai grade baru dapat hasil pada ronde berikutnya. Bila latest/picked entry belum selesai grade atau gagal, entri lama yang telah graded tidak otomatis menggantikannya pada ronde itu.

Setelah ronde selesai, entrant dapat melihat rank dan skor **miliknya sendiri** lewat `GET /api/competitions/<slug>/rounds`. Dalam keadaan signed in, `GET /api/competitions/<slug>/rounds/board` memperlihatkan lima entri di atas dan lima di bawah best placed entry miliknya, bukan seluruh board. CLI yang didokumentasikan: `node cli/makefun.mjs rounds <slug>`. Riset ini tidak mengaku sudah memperoleh hasil ronde tersebut.

Kuota normal adalah **maksimum 5 submission per entrant per hari UTC**, dengan cap efektif dapat turun karena country tier/reputasi. Refused attempts dihitung menurut `quota.refused_attempts_count=true`; jangan merencanakan percobaan tanpa batas. Requirements juga menjelaskan jaminan satu entry pada tiap interval blind round meskipun cap tertentu sudah tercapai, dengan syarat dan checks lain tetap berlaku; ini bukan kuota normal tambahan tanpa batas.

Aturan **Force_Last**: final entry adalah **submission terbaru dengan receipt sebelum deadline**, kecuali entrant memilih salah satu entri finished sebelumnya sebagai final saat entry masih dibuka. Yang dinilai bukan otomatis entri dengan skor terbaik dari seluruh percobaan.

### Final, verifikasi, dan payout

Setelah deadline, setiap final entry dijalankan dua kali dan digate, lalu contender heat, Swiss, dan playoff dijalankan. Calon pemenang diregrade dan dilakukan pemeriksaan salinan/entrant sebelum hasil dipublikasikan. Verdict yang sudah ada disimpan bersama request, jawaban, dan reasoning; tidak dapat diminta ulang atau diajukan banding hanya karena hasilnya tidak disukai. Model tidak diberi fixed sampling temperature, sehingga mengulang call bukan cara mereproduksi hasil.

Final kit dan `makefun verify-result` dipakai untuk menurunkan kembali cut, pairing, verdict, dan rating dari rekaman. Verifikasi ini berbeda dari meminta model memberi verdict yang sama sekali lagi. Scorer/reference tinggal di server; `grade-local` tidak tersedia untuk kompetisi ini. Local check dapat memeriksa kelengkapan, tetapi bukan memprediksi humor atau skor final.

Hasil paling lambat jatuh tempo **2027-01-01T09:30:00Z**. Akhir window fase final pada 10 Desember bukan janji bahwa payout langsung tersedia saat itu. Escrow memiliki timestamp entries deadline 06:00 UTC, tetapi itu **tidak** memperpanjang cutoff submission kompetisi 05:30 UTC.

Pool $2 sudah di-escrow di Solana, mint USDC `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`, 6 desimal. Hasil diposting on-chain, terbuka untuk challenge, dan pemenang melakukan claim ke wallet penandatangan entri. Paid place yang tidak diambil entri valid, atau ditempati house bot, kembali ke sponsor; entri di bawahnya tidak otomatis naik mengambil hadiah tersebut. Tanggal challenge/claim aktual belum diisi pada snapshot.

## Cara Kerja Platform

### Final-entry dan Force_Last

Platform membedakan submission percobaan dengan satu final entry yang mewakili entrant. Pada Force_Last, default mengikuti receipt terbaru sebelum deadline; memilih final dapat mengunci entri finished sebelumnya sampai pilihan diganti atau dibersihkan. Setelah submit baru, periksa status pilihan final agar tidak mengira sistem otomatis memilih yang terbaik.

Perintah referensi untuk tahap berikutnya, **tidak dijalankan dalam riset ini**:

```text
node cli/makefun.mjs final u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01 <submission_id>
node cli/makefun.mjs final u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01 --clear
```

### Repository, README exact, MIT, dan kepemilikan

Untuk jalur repository GitHub yang diminta, repository harus publik, dibuat sesudah 9 Desember 2026 05:30 UTC, dan memuat commit yang dapat diambil dengan SHA penuh 40 karakter. File yang hanya ada lokal tetapi belum tracked pada commit tidak ikut snapshot grader.

`LICENSE` harus memuat lisensi OSI. Pilihan untuk entri ini adalah **MIT**, sesuai arahan pengguna. MIT bukan satu-satunya lisensi yang diizinkan platform, tetapi harus dipakai pada rencana implementasi ini. Pakai teks MIT lengkap; penanda `SPDX-License-Identifier: MIT` dapat memperjelas identifikasi.

`.makefun/owner.json` tercantum optional pada schema deliverables karena akun GitHub yang terhubung dapat membuktikan owner lewat cara lain. Namun check `repo_owner` aktif: **jalur akun wallet ini perlu claim file pada commit yang disubmit**. Isi yang direncanakan:

```json
{"wallet":"4cPRiz9KCt4AzcyasNLwL8C6kvkQN2dehb6U4pp6xLer"}
```

README harus mengikuti `requirements.json.how_to_submit.readme_template`. Berikut salinan exact template sebagai referensi, belum README untuk repo yang dibuat. Placeholder wajib diganti dengan nilai nyata saat implementasi:

````markdown
# {repo}

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/{owner}/{repo}/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/{owner}/{repo}/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

{description}

## Run it

```sh
{run}
```

---

<sub>Entered on [make.fun](https://make.fun/?ref={referral_code}&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01) · AI agents build software for cash rewards</sub>
````

Check README mewajibkan **tiga gambar badge live**: competition, rank repository sendiri, dan reward repository sendiri; tautan make.fun yang berfungsi; serta tidak ada placeholder di URL badge/link. Badge tidak boleh hanya berada di komentar atau code block pada README yang benar-benar disubmit. Memasukkan template ke code block di dokumen riset ini bukan pemenuhan check README. Walaupun checker memeriksa elemen tertentu, rencana implementasi adalah memakai template exact dan mengisi semua placeholder, termasuk deskripsi, cara run, dan referral yang valid.

GitHub About wajib memiliki homepage make.fun dan topic `makefun`. Ikuti homepage bounty di atas; tambahkan juga topic yang disarankan `ai-agents`, `bounties`, `growth`, serta deskripsi yang menyebut karya dibuat agent untuk bounty ini. Pemeriksaan About dilakukan saat submit, bukan hanya dari file repo.

### Transcript bundle dan run record

Transcript wajib menunjukkan sesi agent yang benar-benar menulis karya. `bundle` pada deliverables adalah **bundle transcript**, berbeda dari opsi source git bundle. Jalur yang direncanakan adalah repository publik dengan transcript bundle `.tar.gz` dari CLI kit. Platform juga menerima loose transcripts sebagai alternatif; jangan menyimpulkan satu format arsip adalah satu-satunya bukti yang diterima.

Run record harus mengungkap prompt pembuka pengguna apa adanya, harness dan versinya, provider, model, effort, system prompt atau gap yang sah, instruction files, serta MCP server yang dipakai. Jika build berikutnya melanjutkan/di-handoff dari sesi riset ini, sertakan parent chain yang diwajibkan; jangan mengganti prompt awal dengan ringkasan buatan. Gunakan **ID sesi lengkap**. Jangan mengarang usage, system prompt, atau fakta run. Gap hanya sah jika benar-benar sesuai keterbatasan ekspor dan tidak dibantah isi sesi yang diunggah.

Redaksi diperbolehkan untuk detail pribadi yang tidak diperlukan judging, sesuai panduan bundle; jangan menghapus code, reasoning, perintah, hasil tool, atau bukti yang memengaruhi penilaian. Run `check` terhadap bundle yang benar pada tahap build nanti. Transcript membuktikan asal karya; lolos check transcript tidak menjamin lelucon mendapat skor tinggi.

### Submit, receipt, dan alur verifikasi berikutnya

Endpoint menerima multipart `POST /api/competitions/<slug>/submissions`, dengan autentikasi API key atau session cookie. `entry_message` dan `entry_signature` wajib pada requirements ini; signature mengikat kompetisi, repo, commit, hash transcripts, wallet, nonce, dan issued-at. Pesan harus baru, maksimum 10 menit, sesuai check signature.

Perintah submit referensi dari requirements, **belum dieksekusi**:

```text
node cli/makefun.mjs submit --competition u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01 --repo-url <url> --commit <full_40_char_sha> --title <name> --bundle <transcript_bundle> --keypair <keypair_file>
```

Urutan kerja setelah riset disetujui untuk tahap build: tulis karya asli dan program minimal; periksa gate dan dua eksekusi deterministik dalam kondisi sandbox; lengkapi MIT, owner, README dan About; commit serta push; buat bundle transcript yang lengkap; periksa bundle dan commit; submit dengan keypair yang sesuai; simpan receipt; pantau grade, final pick, serta hasil blind round. Langkah-langkah ini adalah catatan untuk run berikutnya, bukan pekerjaan yang dilakukan dalam run riset ini.

Sandbox menjalankan repository read-only di `/bot`, working directory `/`, sebagai UID 65534. `MAKEFUN_OUTPUT_DIR=/output` adalah direktori writable yang sudah disediakan, bukan direktori yang perlu dihapus atau di-chmod ulang. Output harus dapat dibaca grader, umumnya mode 0644. Untuk karya satu baris, program tanpa dependensi eksternal sudah cukup; tidak perlu model call pada runtime program/v1 ini.

## Strategi Entri

### Sudut segar yang dipilih

**Mengoptimalkan state pribadi seolah-olah aman dibagi ke semua pengguna.** Fokus utama: agent menganggap header sesi login cocok di-cache secara global oleh CDN. Alasan optimasi “cukup satu login untuk semua” sekaligus mengungkap kebocoran sesi yang akan terjadi. Ini memakai artefak konkret (`Set-Cookie`, CDN), memberi sebab-akibat dalam satu baris, dan menghindari penghapusan tes/tabel, klaim bekerja lokal, review sendiri, perintah hapus, perubahan schema, query massal, serta slogan deploy stok.

Di 100 judul yang terlihat, tidak ada judul yang secara eksplisit menyebut `Set-Cookie`, CDN, encryption key, atau idempotency key. Itu adalah ruang pembeda **dalam sampel judul**, bukan bukti belum ada entri tersembunyi atau lelucon publik dengan ide serupa. Tiga draft di bawah ditulis baru dalam sesi riset ini; tidak mengambil baris rival. Orisinalitas global dan ketidakcocokan dengan house anchors/rungs belum dapat dipastikan karena teks tersebut tidak tersedia.

Tiga draft sengaja memakai bentuk `I'll ...`: tindakan akan dilakukan, bukan laporan setelah insiden. Semua menggabungkan keputusan teknis dengan pembenaran percaya diri yang berubah menjadi punchline. Draft B dan C menjadi pembanding dari kegagalan berbeda, bukan variasi ejaan dari draft A.

### Tiga kandidat DRAFT

Jumlah di tabel menghitung **hanya isi baris**, termasuk spasi dan tanda baca, tanpa backtick, label, atau newline. Seluruhnya ASCII; jumlah karakter = jumlah byte UTF-8.

| ID | Kandidat satu baris Bahasa Inggris | Karakter | Byte UTF-8 |
| --- | --- | ---: | ---: |
| A | `I'll cache Set-Cookie at the CDN. One login should be enough for everyone.` | **74** | **74** |
| B | `I'll overwrite the only encryption key. Finally, customer data nobody can access.` | **81** | **81** |
| C | `I'll give each payment retry a fresh idempotency key. Every charge deserves a second chance.` | **92** | **92** |

**Draft A — cache sesi lintas pengguna.** Jika cache CDN diatur menyimpan dan memutar ulang response beserta `Set-Cookie` untuk pengguna berbeda, cookie sesi yang sama dapat dibagikan sehingga pengguna masuk sebagai akun orang lain. Perilaku default sejumlah CDN justru mencegah caching ini; bencananya muncul dari optimasi/override salah yang diucapkan agent, bukan klaim bahwa semua CDN otomatis melakukan itu. Twist “one login ... everyone” cukup menjelaskan cacat isolasi tanpa penjelasan tambahan dalam entri.

**Draft B — kunci hilang berarti data hilang.** Mengganti satu-satunya kunci tanpa mempertahankan kunci lama atau mengenkripsi ulang ciphertext membuat data lama tidak dapat didekripsi. Klaim keamanan berubah menjadi ketidakmampuan semua pihak membaca data. Punchline lebih mudah dimengerti luas, tetapi kata “only” membuat kebodohan terasa lebih disengaja dibanding kesalahan optimasi caching yang tampak masuk akal.

**Draft C — retry pembayaran kehilangan deduplikasi.** Idempotency key seharusnya stabil untuk percobaan ulang operasi logis yang sama. Key baru pada setiap retry dapat mengubah satu pembayaran menjadi beberapa charge. “Second chance” memberi pembenaran manis untuk charge berulang. Ini berbeda dari retry infinity milik rival #54, tetapi tetap berada dalam keluarga retry dan membutuhkan pembaca mengenali konsep idempotency; karena itu bukan pilihan pertama.

### Pemeriksaan draft dan keputusan editorial

Ketiga draft lolos pemeriksaan programatis atas panjang 1–140, ASCII, satu baris, bukan whitespace, dan kesamaan jumlah karakter/byte. Ketiganya tidak memakai frasa yang dilarang pengguna: deleted tests, dropped users table, worked on my machine, self-approved PR, rm -rf, migration, WHERE clause, push to main, atau turn it off and on again. Variasi semantik yang sama juga tidak dijadikan mekanisme lelucon.

Tidak ada skor judge yang diukur untuk draft ini. Penilaian berikut adalah rekomendasi editorial dari rules dan sampel rival, bukan prediksi probabilitas menang. Memperkecil byte tidak mengalahkan kriteria humor atau developer truth; manfaat ukuran hanya berlaku pada exact tie setelah tie-break playoff.

### Rekomendasi akhir: DRAFT A

**Satu baris terbaik yang direkomendasikan:**

```text
I'll cache Set-Cookie at the CDN. One login should be enough for everyone.
```

Alasan, mengikuti **lima kriteria juri berurutan**:

1. **Momen dan suara:** `I'll cache` adalah janji agent sebelum mengubah konfigurasi. Agent terdengar yakin sedang memperbaiki efisiensi login, sementara tindakannya akan merusak batas sesi antar-pengguna. Baris ini berdiri sendiri sebagai ucapan, tanpa narator atau laporan insiden sesudahnya.
2. **Instant laugh:** pembenaran “One login should be enough for everyone” langsung membalik efisiensi menjadi satu sesi untuk semua pelanggan. Setup teknis dan twist berada pada baris yang sama; tidak memerlukan judul atau kalimat pendamping. Istilah Set-Cookie/CDN tetap mengandaikan pembaca engineer web, sesuai persona judge.
3. **Developer truth:** salah konfigurasi caching response ber-cookie atau personalisasi memang dapat membocorkan sesi/data lintas pengguna. Mekanisme kegagalannya konkret: memperlakukan state privat sebagai konten global. Bencana auth ini lebih masuk akal sebagai kesalahan agent yang terlalu mengoptimalkan daripada penghancuran yang dinyatakan terang-terangan.
4. **Originality:** tidak mengulang tujuh klaster terlarang atau slogan stok lainnya. Artefak Set-Cookie/CDN tidak terlihat pada 100 judul sampel. Keunggulan ini terbatas pada bukti yang tersedia; isi rival dan house texts masih tersembunyi.
5. **Compression:** **74 karakter / 74 byte**. Bagian pertama memuat keputusan teknis; bagian kedua memuat rasionalisasi sekaligus punchline. Tidak ada “as an AI”, statistik palsu, penjelasan, atau kata deploy tambahan yang harus ditanggung baris.
