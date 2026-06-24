import sqlite3

def get_sources():
    conn = sqlite3.connect('./data/data.db')
    data = conn.execute("SELECT name FROM data_source").fetchall()
    conn.close()
    return(data)

def upload_data(name, h, v):
    conn = sqlite3.connect('./data/data.db')
    source = conn.execute('SELECT * FROM data_source WHERE name = ?', (name,)).fetchall()
    if source:
        conn.execute(f'DELETE FROM data WHERE source = "{source[0][0]}"')
        for pair in zip(h,v):
            conn.execute(f'INSERT INTO data (source, hour, trafic) VALUES ({source[0][0]},{pair[0]},{pair[1]})')
        conn.commit()
        print(name, '- данные обновлены')
    else:
        conn.execute("INSERT INTO data_source (name) VALUES (?)", (name,))
        conn.commit()
        source = conn.execute('SELECT * FROM data_source WHERE name = ?', (name,)).fetchall()
        print(source)
        for pair in zip(h,v):
            conn.execute(f"INSERT INTO data (source, hour, trafic) VALUES ({source[0][0]},{pair[0]},{pair[1]})")
        conn.commit()
        print(name, '- данные загружены')
    conn.close()

def get_data(name):
    conn = sqlite3.connect('./data/data.db')
    source = conn.execute('SELECT * FROM data_source WHERE name = ?', (name,)).fetchall()
    if source:
        return conn.execute('SELECT * FROM data WHERE source = ?', (source[0][0], )).fetchall()
