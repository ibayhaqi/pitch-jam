# Konsep pitch

Slogan Imam: "buat sedikit lebih beda lebih baik daripada sedikit lebih
baik" — sedikit lebih beda mengalahkan sedikit lebih baik. Pitch ini
menjadikan slogan itu mesin replayability-nya: pemain tidak pernah
menjadi lebih kuat, hanya lebih aneh.

## Draf awal (iterasi 1)

Name: Slightly Different
Hook: A one-room platformer where you never get stronger, only stranger.
Core loop: Cross one room; each door mutates a rule.
Why replay: Every run mutates differently.

## Penyempurnaan (iterasi 2)

- Hook diperjelas: pintu memutasi aturan ruangan, bukan meng-upgrade
  pemain — belokan konkret, bukan label generik.
- Core loop dibuat vivid untuk 30 detik pertama: tiga pintu, tiga
  contoh mutasi (gravitasi miring, lantai hanya ada saat bergerak,
  bayangan melangkah duluan), lalu improvisasi.
- Why replay menutup dengan slogan dalam bahasa Inggris: "a little
  more different beats a little better" — alasan run ke-100 tetap
  mengejutkan: penguasaan berarti beradaptasi lebih cepat, bukan
  menggiling angka lebih besar.
- Buildable: satu ruangan, tiga mutasi aturan, scope kecil.

## Backup concept (prepared 2026-12-08, in case round 5 ranks poorly)

Submitted concept: "Slightly Different" — doors mutate the room's rules; mastery is adaptation speed.

Backup concept, deliberately different in kind (the room learns YOU, not the other way round):

Name: The Room Remembers
Hook: A one-room escape game where the room studies how you play — your favorite route, your panic jump, your go-to hiding spot — and quietly rearranges itself to counter your habits.
Core loop: In the first 30 seconds you escape a plain room any way you like; each escape teaches the room one habit of yours, and the next room is built to punish exactly that habit, so you must invent a new way out every run.
Why replay: Run 100 is a duel with your own muscle memory: the better you get, the smarter your opponent becomes, and the only winning strategy is to keep becoming someone slightly different.

Use only if the round 5 rank is outside the top 10 and Imam approves a revision before the final (Tue 8 Dec 23:35 WIB). If the rank is inside the top 10, keep "Slightly Different".

## Revisi v2 — "Slightly Different" dipertajam (disetujui Imam, 8 Des 2026)

Hasil ronde 5: peringkat **500 dari 3.579** (skor 513402), field 4.227
submission — di luar 10 besar dan tepat di batas 500 peserta heat
final. Kritik terhadap v1: replayability masih berupa janji tanpa
mekanisme konkret, dan tidak ada taruhan/fail state yang bisa
dibayangkan pemain dalam 30 detik pertama.

Imam memilih mempertajam konsep yang sama (bukan mengganti ke "The
Room Remembers"):

Name: Slightly Different
Hook: A one-room platformer where you carry a brim-full glass of water to the exit, and every door you open mutates one rule of the room.
Core loop: In 30 seconds you edge across the room without spilling; one door tilts gravity so the water sloshes, another makes the floor exist only while you move, a third sends your shadow ahead to bump the glass — spill and you restart.
Why replay: Mutations stack in new orders every run, so the room you mastered yesterday betrays you today: you win by adapting, not by getting stronger — a little more different beats a little better.

Alasan perubahan:
- **Taruhan konkret:** gelas penuh air yang harus dibawa tanpa tumpah
  memberi fail state yang langsung terbayang ("spill and you
  restart") dan membuat tiap mutasi terasa akibatnya pada benda yang
  sama (air berguncang saat gravitasi miring, bayangan menabrak
  gelas).
- **Mekanisme replayability eksplisit:** mutasi *menumpuk dalam
  urutan baru* tiap run — alasan run ke-100 berbeda menjadi sistem,
  bukan janji; ruangan yang dikuasai kemarin "mengkhianati" hari ini.
- Slogan tetap menjadi jiwa penutup; satu ruangan tetap sangat
  buildable.

Ukuran final: 602 karakter, 108 kata, 4 baris (batas bounty 800
karakter / 120 kata). Revisi ini dikerjakan atas persetujuan Imam
pada 8 Des 2026 sebelum final 23:35 WIB; pengiriman dilakukan agen
utama setelah sesi build selesai.

## Sesi polish/repair (8 Des 2026, setelah sesi build v2)

Penilaian ulang v2 terhadap kriteria juri: orisinalitas, kejelasan
30 detik, dan buildability sudah kuat; titik terlemah tersisa adalah
replayability — "stack in new orders" masih mengklaim sistem tanpa
menunjukkannya. Perbaikan yang dilakukan:

- **Teks Why replay dipertajam:** "Mutations stack in new orders"
  menjadi "Mutations compound in new orders every run — tilted
  gravity while your shadow bumps the glass —", yaitu contoh konkret
  dua mutasi yang berpadu, agar mekanisme replayability terlihat,
  bukan sekadar dijanjikan. Penutup "yesterday's mastered room
  betrays you today" mempertahankan nada yang sama dengan kata lebih
  sedikit. Ukuran baru: 651 karakter, 116 kata, 4 baris.
- **Penjaga konsistensi diperluas di `validate()`:** tiga contoh
  mutasi (gravitasi miring, lantai hanya saat bergerak, bayangan
  menabrak gelas), fail state "spill and you restart", mekanisme
  compounding + urutan baru, kontinuitas taruhan gelas dari Hook ke
  Core loop, dan larangan newline tersembunyi di dalam baris (celah
  format yang sebelumnya tidak tertutup). Edit masa depan yang
  membuang salah satu elemen inti akan gagal keras.
- **Tes diperluas 4 → 13:** sembilan tes penjaga memberi salinan
  baris yang dirusak ke `validate()` dan memastikan penolakan;
  dibuktikan juga saat runtime — varian rusak lokal (fail state
  dihapus) berhenti dengan ValueError dan tidak menulis entry.txt.
  Output tetap deterministik (dua run byte-identik, mode 644).

Teks entri final sesi ini:

Name: Slightly Different
Hook: A one-room platformer where you carry a brim-full glass of water to the exit, and every door you open mutates one rule of the room.
Core loop: In 30 seconds you edge across the room without spilling; one door tilts gravity so the water sloshes, another makes the floor exist only while you move, a third sends your shadow ahead to bump the glass — spill and you restart.
Why replay: Mutations compound in new orders every run — tilted gravity while your shadow bumps the glass — so yesterday's mastered room betrays you today: you win by adapting, not by getting stronger — a little more different beats a little better.
