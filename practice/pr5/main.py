import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("./practice/pr5/data.csv", encoding="utf-8") # надо было писать от корня путь чтобы работало считываение файла
df = df[df["sensor_ok"] == 1]          # отбрасываем недостоверные строки

print("Количество достоверных отсчётов:", len(df))
print(df.describe())

t = df["time_ms"] / 1000.0             # перевод в секунды
plt.figure(figsize=(10, 4))
plt.plot(t, df["voltage"])
plt.xlabel("Время, с")
plt.ylabel("Напряжение, В")
plt.title("Телеметрия с аналогового входа A0")
plt.grid(True)
plt.tight_layout()
plt.savefig("telemetry_plot.png", dpi=150)
plt.show()