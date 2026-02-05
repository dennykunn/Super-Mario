# Super Mario Game

Game platformer klasik Super Mario dengan 2 versi: Python (Pygame) dan Web (HTML5/JavaScript).

## Fitur Game

### Gameplay
- **Karakter Mario** yang bisa bergerak dan lompat
- **Platform** dengan berbagai jenis (tanah, bata, pipa)
- **Mystery Blocks** (blok ?) yang memberi koin saat dipukul dari bawah
- **Musuh Goomba** yang berjalan bolak-balik
- **Koin** untuk dikumpulkan
- **Sistem nyawa** (3 lives)
- **Skor dan High Score**
- **Efek invincibility** setelah terkena musuh

### Kontrol
| Aksi | Keyboard |
|------|----------|
| Gerak Kiri | `←` atau `A` |
| Gerak Kanan | `→` atau `D` |
| Lompat | `SPACE`, `↑`, atau `W` |
| Pause | `ESC` |

## Struktur Folder

```
Super-Mario/
├── README.md
├── python-version/
│   ├── main.py
│   └── requirements.txt
└── web-version/
    └── index.html
```

---

## Versi Python (Pygame)

### Persyaratan
- Python 3.8 atau lebih baru
- Pygame 2.5.0 atau lebih baru

### Instalasi

```bash
cd python-version
pip install -r requirements.txt
```

### Menjalankan Game

```bash
python main.py
```

### Screenshot Fitur
- Menu utama dengan instruksi
- Gameplay dengan platform, musuh, dan koin
- Pause menu
- Game over screen dengan high score

---

## Versi Web (HTML5/JavaScript)

### Persyaratan
- Browser modern (Chrome, Firefox, Edge, Safari)
- Tidak perlu instalasi tambahan

### Menjalankan Game

1. **Cara Paling Mudah:**
   - Klik dua kali file `index.html` di folder `web-version`
   - Game akan terbuka di browser default

2. **Menggunakan Live Server (Opsional):**
   ```bash
   cd web-version
   # Jika menggunakan VS Code, gunakan extension Live Server
   # Atau gunakan Python:
   python -m http.server 8000
   ```
   Lalu buka `http://localhost:8000` di browser

### Fitur Web Version
- **Responsif** - Mendukung tampilan mobile
- **Kontrol Sentuh** - Tombol virtual untuk perangkat mobile
- **High Score** tersimpan di localStorage
- **Efek partikel** saat mengambil koin atau mengalahkan musuh
- **Animasi** karakter dan musuh
- **Awan bergerak** untuk efek parallax

---

## Cara Bermain

1. **Mulai Game** - Tekan SPACE di menu utama
2. **Bergerak** - Gunakan tombol panah atau WASD
3. **Lompat** - Tekan SPACE untuk melompat
4. **Kumpulkan Koin** - Setiap koin bernilai 50 poin
5. **Pukul Mystery Block** - Lompat dan pukul dari bawah untuk mendapat koin (+100 poin)
6. **Kalahkan Musuh** - Injak Goomba dari atas (+100 poin)
7. **Hindari Musuh** - Jangan terkena Goomba dari samping
8. **Jangan Jatuh** - Jatuh dari layar mengurangi nyawa

## Tips Bermain

- Manfaatkan platform untuk menghindari musuh
- Injak musuh untuk mendapat poin bonus
- Pukul semua mystery block untuk koin tambahan
- Perhatikan pola gerakan musuh sebelum melompat

## Perbedaan Versi

| Fitur | Python | Web |
|-------|--------|-----|
| Instalasi | Perlu Pygame | Tidak perlu |
| Performa | Native | Browser-dependent |
| High Score | Per session | Tersimpan di localStorage |
| Mobile Support | Tidak | Ya |
| Efek Partikel | Tidak | Ya |
| Offline | Ya | Ya |

## Pengembangan Lanjutan

Ide untuk pengembangan:
- [ ] Tambah lebih banyak level
- [ ] Power-ups (jamur, bintang)
- [ ] Lebih banyak jenis musuh
- [ ] Sistem checkpoint
- [ ] Background music dan sound effects
- [ ] Level editor

---

## Lisensi

Proyek ini dibuat untuk tujuan edukasi dan pembelajaran.
Super Mario adalah trademark dari Nintendo.

## Credits

- Game engine: Pygame (Python) / Canvas API (Web)
- Desain karakter: Pixel art style inspired by original Super Mario Bros
