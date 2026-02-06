import easyocr
import os
import warnings  # <--- 1. Добавляем библиотеку для работы с предупреждениями

# 2. Говорим: "Игнорируй предупреждения от загрузчика данных PyTorch"
warnings.filterwarnings("ignore", category=UserWarning, module='torch.utils.data.dataloader')
# Инициализируем нейросеть один раз (это может занять пару секунд при старте)
# gpu=False (если у тебя нет мощной видеокарты NVIDIA, иначе поставь True для скорости)
reader = easyocr.Reader(['en'], gpu=False)


def read_card_name_ai(image_path):
    print(f"🤖 AI анализирует изображение: {image_path}...")

    if not os.path.exists(image_path):
        print("Файл не найден.")
        return None

    try:
        # Нейросеть читает текст
        # detail=0 означает, что нам нужен только текст, без координат букв
        result = reader.readtext(image_path, detail=0)

        # EasyOCR вернет список всех найденных слов: ['Basic', 'Pikachu', '60 HP', 'Illustrator...']
        print(f"Найдено слов: {result}")

        # --- ФИЛЬТРАЦИЯ (ЛОГИКА) ---
        # Нам нужно найти имя карты среди кучи мусора (HP, атаки, тип).
        # Обычно имя карты — это:
        # 1. Одно из первых слов
        # 2. Начинается с большой буквы
        # 3. Не является служебным словом (Basic, Stage, HP)

        banned_words = ["Basic", "Stage", "HP", "Trainer", "Item", "Energy", "VMAX", "VSTAR"]

        possible_names = []
        for word in result:
            # Убираем короткие слова и цифры
            if len(word) < 3 or word.isdigit():
                continue

            # Если слово не в списке запрещенных
            if word not in banned_words:
                possible_names.append(word)

        # Берем первое подходящее слово (обычно имя написано самым крупным шрифтом сверху)
        if possible_names:
            # Часто имя состоит из двух слов (напр. "Flying Pikachu"), попробуем взять первые 1-2 слова
            card_name = possible_names[0]

            # Если следующее слово тоже похоже на часть имени, добавим его
            if len(possible_names) > 1:
                # Простая эвристика: если второе слово написано рядом (EasyOCR выдает их по порядку)
                card_name += " " + possible_names[1]

            print(f"🎯 Итоговый вердикт AI: {card_name}")
            return card_name
        else:
            print("AI не нашел подходящего имени.")
            return None

    except Exception as e:
        print(f"Ошибка AI: {e}")
        return None


# ТЕСТ
if __name__ == "__main__":
    # Убедитесь, что файл temp_card.jpg существует
    read_card_name_ai("temp_card.jpg")