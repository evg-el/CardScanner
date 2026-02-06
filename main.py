import os
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime

# Импортируем наши модули (файлы должны лежать рядом)
from scraper import get_card_price
from camera import start_camera
from recognizer import read_card_name_ai

# --- НАСТРОЙКА GOOGLE ТАБЛИЦЫ ---
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name("creds.json", scope)
client = gspread.authorize(creds)
sheet_name = "Card Scaner"  # Проверь, что имя совпадает
sheet = client.open(sheet_name).sheet1


def add_to_sheet(name, link, price):
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    sheet.append_row([date, name, link, price])
    print(f"✅ Записано в таблицу: {name} - {price}")


def main():
    while True:
        print("\n" + "=" * 30)
        print("   POKEMON CARD SCANNER v1.0   ")
        print("=" * 30)
        action = input("Нажми Enter, чтобы открыть камеру (или 'exit' для выхода): ")

        if action.lower() == 'exit':
            break

        # ШАГ 1: КАМЕРА
        print("📸 Запускаю камеру... (Наведи и нажми 'S')")
        image_path = start_camera()

        if not image_path:
            print("Снимок не был сделан. Возврат в меню.")
            continue

        # ШАГ 2: РАСПОЗНАВАНИЕ (AI)
        print("🧠 AI читает карту...")
        ai_text = read_card_name_ai(image_path)

        if not ai_text:
            ai_text = ""
            print("AI не смог прочитать текст.")

        # ШАГ 3: ПРОВЕРКА ЧЕЛОВЕКОМ (Важно!)
        print(f"\n--- РЕЗУЛЬТАТ AI: {ai_text} ---")
        user_correction = input(f"Нажми Enter, если верно, или введи правильное название: ")

        # Если пользователь нажал Enter, оставляем версию AI. Если ввел текст - берем его.
        final_name = user_correction if user_correction else ai_text

        if not final_name:
            print("Пустое название. Пропускаем.")
            continue

        # ШАГ 4: ПОИСК ЦЕНЫ
        print(f"🔎 Ищу цену для: {final_name}...")
        url, price = get_card_price(final_name)

        if url and price:
            print(f"💰 ЦЕНА: {price}")

            # ШАГ 5: СОХРАНЕНИЕ
            save = input("Сохранить в Google Таблицу? (y/n): ")
            if save.lower() == 'y':
                add_to_sheet(final_name, url, price)
        else:
            print("❌ Цена не найдена (попробуй уточнить название, например 'Meloetta BKT 85').")

        # Удаляем временное фото, чтобы не засорять комп
        if os.path.exists(image_path):
            os.remove(image_path)


if __name__ == "__main__":
    main()