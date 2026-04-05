import mysql.connector

def koneksi():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="survey_db",
        port=3306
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