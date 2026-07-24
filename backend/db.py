import sqlite3

conn = sqlite3.connect("jarvis.db")
cursor = conn.cursor()

query = "CREATE TABLE IF NOT EXISTS sys_command(id integer primary key, name VARCHAR(100), path VARCHAR(1000))"
cursor.execute(query)
query = "CREATE TABLE IF NOT EXISTS web_command(id integer primary key, name VARCHAR(100), url VARCHAR(1000))"
cursor.execute(query)

# query = "INSERT INTO sys_command VALUES (null,'whatsapp', 'C:\\Program Files\\WindowsApps\\5319275A.WhatsAppDesktop_2.2518.3.0_x64__cv1g1gvanyjgm\\WhatsApp.exe')"
# cursor.execute(query)
# conn.commit()

# query = "INSERT INTO web_command VALUES (null,'hotstar', 'https://www.hotstar.com/in/home?ref=%2Fin')"
# cursor.execute(query)
# conn.commit()

#     COMMAND TO DELETE QUERY FROM THE DATABASE

# query = "DELETE FROM web_command WHERE name = 'hotstar'"            # EDIT ACCORDING TO THE QUERY
# cursor.execute(query)
# conn.commit()

# query = "INSERT INTO sys_command VALUES (null,'ms paint', 'C:\Program Files\WindowsApps\Microsoft.Paint_11.2503.381.0_x64__8wekyb3d8bbwe\PaintApp\mspaint.exe')"
# cursor.execute(query)
# conn.commit()

# query = "INSERT INTO sys_command VALUES (null,'calculator', 'C:\Program Files\WindowsApps\Microsoft.WindowsCalculator_11.2502.2.0_x64__8wekyb3d8bbwe\CalculatorApp.exe')"
# cursor.execute(query)
# conn.commit()

# query = "INSERT INTO sys_command VALUES (null,'prime video', 'C:\Program Files\WindowsApps\AmazonVideo.PrimeVideo_1.0.174.0_x64__pwbj9vvecjh7j\PrimeVideo.exe')"
# cursor.execute(query)
# conn.commit()

# query = "INSERT INTO sys_command VALUES (null,'camera', 'C:\Program Files\WindowsApps\Microsoft.WindowsCamera_2025.2502.17.0_x64__8wekyb3d8bbwe\WindowsCamera.exe')"
# cursor.execute(query)
# conn.commit()

# query = "INSERT INTO sys_command VALUES (null,'telegram', 'C:\Program Files\WindowsApps\TelegramMessengerLLP.TelegramDesktop_5.14.2.0_x64__t4vj0pshhgkwm\Telegram.exe')"
# cursor.execute(query)
# conn.commit()



# query = "INSERT INTO web_command VALUES (null,'amazon', 'https://www.amazon.in/')"
# cursor.execute(query)
# conn.commit()

# query = "INSERT INTO web_command VALUES (null,'flipkart', 'https://www.flipkart.com/')"
# cursor.execute(query)
# conn.commit()

# query = "INSERT INTO web_command VALUES (null,'you tube', 'https://www.youtube.com/?gl=IN')"
# cursor.execute(query)
# conn.commit()