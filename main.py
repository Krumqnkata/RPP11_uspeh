import pandas as pd
from audio import create_audio, play_audio


def main() -> None:
    # Зареждане на CSV файла (при нужда сменете разделителя на sep=";")
    df = pd.read_csv("ocenki.csv")
    print(f"Заредени ученици: {len(df)}")

    # Имената на колоните в ocenki.csv — проверете и нагласете при нужда
    col_klas = "Клас"
    col_ime = "Име"
    grade_cols = ["Математика", "БЕЛ", "Програмиране"]

    # Задача 1: Среден успех за всеки ред (незакръглен за точно сравнение)
    df["sreden_uspeh"] = df[grade_cols].mean(axis=1)

    print("\n--- Среден успех на всеки ученик ---")
    for _, row in df.iterrows():
        print(f"{row[col_klas]} | {row[col_ime]} | {row['sreden_uspeh']:.2f}")

    # Задача 2: Най-висок среден успех общо за 11. А и 11. Б преди закръгляване
    max_uspeh = df["sreden_uspeh"].max()
    top_students = df[df["sreden_uspeh"].round(9) == round(max_uspeh, 9)]

    print(f"\nНай-висок среден успех: {max_uspeh:.2f}")
    print("Ученици с най-висок успех:")
    for _, row in top_students.iterrows():
        print(f"- {row[col_klas]} | {row[col_ime]} ({row['sreden_uspeh']:.2f})")

    # Задача 3: Списък с имената, генериране на imenata.mp3 и възпроизвеждане
    imena = top_students[col_ime].tolist()
    audio_path = create_audio(imena)
    play_audio(audio_path)


if __name__ == "__main__":
    main()
    
