import psycopg2
import matplotlib.pyplot as plt

# Подключение к базе данных
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="datta",
    user="postgres",
    password="1234"
)
cursor = conn.cursor()

# Получаем данные из таблицы datta
cursor.execute("SELECT latitude, longitude, rsrp FROM datta WHERE latitude != 0 AND longitude != 0")
rows = cursor.fetchall()

conn.close()

# Разделяем данные
latitudes = [r[0] for r in rows]
longitudes = [r[1] for r in rows]
rsrp = [r[2] for r in rows]

print(f"Получено {len(rows)} записей")

# График координат
plt.figure(figsize=(8, 6))
plt.scatter(longitudes, latitudes, s=10, alpha=0.7)
plt.xlabel("Долгота")
plt.ylabel("Широта")
plt.title("Карта GPS точек")
plt.grid(True)
plt.show()

# График с цветом по уровню сигнала
plt.figure(figsize=(8, 6))
scatter = plt.scatter(longitudes, latitudes, c=rsrp, s=10, cmap='plasma')
plt.colorbar(scatter, label='RSRP (уровень сигнала)')
plt.xlabel("Долгота")
plt.ylabel("Широта")
plt.title("Точки с уровнем сигнала")
plt.grid(True)
plt.show()