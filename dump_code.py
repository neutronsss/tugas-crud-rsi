import os

# Nama file hasil gabungan
output_file = "seluruh_proyek.txt"
# Folder yang ingin diabaikan agar tidak kepanjangan
ignore_dirs = [".venv", "__pycache__", ".git", "alembic"]

with open(output_file, "w", encoding="utf-8") as outfile:
    for root, dirs, files in os.walk("."):
        # Abaikan folder yang tidak perlu
        dirs[:] = [d for d in dirs if d not in ignore_dirs]
        
        for file in files:
            # Hanya ambil file python dan .env.example
            if file.endswith(".py") or file == ".env.example":
                file_path = os.path.join(root, file)
                outfile.write(f"\n{'='*50}\n")
                outfile.write(f"FILE: {file_path}\n")
                outfile.write(f"{'='*50}\n\n")
                
                with open(file_path, "r", encoding="utf-8") as infile:
                    outfile.write(infile.read())
                outfile.write("\n")

print(f"Berhasil! Semua kode sudah digabung ke {output_file}")