"""One Perfect Dish: Rendang Daging Sapi.

Writes the recipe to /output/entry.txt (MAKEFUN_OUTPUT_DIR).
Deterministic, no network, no randomness.
"""
import os

RECIPE = """Rendang Daging Sapi (4 porsi)

Bahan: 500 g daging sapi sengkel, potong 4 cm; 500 ml santan kental dari 1 butir kelapa; 100 g cabai merah keriting; 8 bawang merah; 4 bawang putih; 3 cm jahe; 3 cm lengkuas, geprek; 2 batang serai, geprek; 3 lembar daun jeruk; 2 lembar daun kunyit, simpulkan; 1 sdt ketumbar sangrai; 1/2 sdt jintan; 1 sdt garam; 1 sdt gula merah.

Cara: Haluskan cabai, bawang merah, bawang putih, jahe, ketumbar, dan jintan. Tumis bumbu halus dengan lengkuas, serai, daun jeruk, dan daun kunyit sampai harum dan berminyak, sekitar 5 menit. Masukkan daging, aduk sampai berubah warna. Tuang santan, tambahkan garam dan gula merah, lalu masak dengan api kecil sambil sesekali diaduk agar santan tidak pecah. Setelah sekitar 2 jam santan menyusut dan berminyak, lanjutkan 30 menit sampai daging empuk dan bumbu mengering kecokelatan. Sajikan hangat dengan nasi putih."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    print(RECIPE)


if __name__ == "__main__":
    main()
