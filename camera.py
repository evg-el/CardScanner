import cv2
import time


def start_camera():
    # cv2.CAP_DSHOW ускоряет запуск на Windows
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    # Устанавливаем разрешение (1280x720 оптимально для OCR)
    cap.set(3, 1280)
    cap.set(4, 720)

    print("Камера запущена. Наведите карту и нажмите 'S'. 'Q' для выхода.")

    last_frame = None

    while True:
        success, img = cap.read()
        if not success:
            print("Не удалось получить изображение")
            break

        # Рисуем прицел
        height, width, _ = img.shape
        box_w, box_h = 300, 420
        x1 = (width - box_w) // 2
        y1 = (height - box_h) // 2
        x2 = x1 + box_w
        y2 = y1 + box_h

        # Копия для отображения (с рамкой)
        display_img = img.copy()
        cv2.rectangle(display_img, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(display_img, "SCAN: Press 'S'", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        cv2.imshow("Card Scanner", display_img)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            last_frame = None
            break

        if key == ord('s'):
            # 1. Сразу сохраняем "чистую" картинку (без зеленой рамки)
            # Вырезаем только область карты
            roi = img[y1:y2, x1:x2]
            filename = "temp_card.jpg"
            cv2.imwrite(filename, roi)

            # 2. Запоминаем успех
            last_frame = filename
            print("Снимок сделан!")
            break  # Выходим из цикла немедленно

    # 3. СРАЗУ закрываем окно и освобождаем камеру
    cap.release()
    cv2.destroyAllWindows()

    # Делаем микро-паузу, чтобы Windows успела закрыть окно до начала тяжелой работы процессора
    time.sleep(0.5)

    return last_frame


if __name__ == "__main__":
    start_camera()