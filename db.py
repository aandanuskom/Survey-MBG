import mysql.connector

def koneksi():
    return mysql.connector.connect(
        host="autorack.proxy.rlwy.net",
        user="root",
        password="cdfwCeqyTmFtzsHBVnGENqUcwVstcQAm",
        database="railway",
        port=48303
    )

def tambah_data(nama, sekolah, kelas, komentar, sentimen):
    conn = koneksi()
    cursor = conn.cursor()

    query = """
    INSERT INTO komentar (nama, sekolah, kelas, komentar, sentimen)
    VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(query, (nama, sekolah, kelas, komentar, sentimen))
    conn.commit()

def ambil_data():
    conn = koneksi()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM komentar")
    return cursor.fetchall()

conn = koneksi()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS komentar (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nama VARCHAR(100),
    sekolah VARCHAR(100),
    kelas VARCHAR(10),
    komentar TEXT,
    sentimen VARCHAR(20),
    tanggal TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
