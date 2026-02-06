from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time


def get_card_price(card_name):
    # --- НАСТРОЙКИ БРАУЗЕРА ---
    chrome_options = Options()
    # Эта настройка скрывает факт, что браузером управляет робот
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    # Если захотите скрыть окно браузера в будущем, раскомментируйте строку ниже:
    # chrome_options.add_argument("--headless") 

    # Запускаем браузер
    print("🌍 Запускаю браузер Chrome...")
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    try:
        clean_name = card_name.replace('(', '').replace(')', '')
        search_url = f"https://www.cardmarket.com/en/Pokemon/Products/Search?searchString={clean_name.replace(' ', '+')}"

        print(f"Иду на сайт: {search_url}")
        driver.get(search_url)

        # Ждем 5 секунд, чтобы сайт прошел проверку "Я не робот" (Cloudflare)
        time.sleep(5)

        # Берем код страницы
        page_source = driver.page_source
        soup = BeautifulSoup(page_source, 'html.parser')

        # --- ЛОГИКА ПОИСКА (Та же, что и раньше) ---
        cards = soup.find_all('a', class_='galleryBox')

        if cards:
            print(f"Найдено результатов: {len(cards)}")
            first_card = cards[0]

            # Ссылка
            relative_link = first_card['href']
            full_link = "https://www.cardmarket.com" + relative_link

            # Цена
            price_container = first_card.find('p', class_='text-muted')
            if price_container:
                price_tag = price_container.find('b')
                if price_tag:
                    price_text = price_tag.text.strip()
                    return full_link, price_text

        # Проверка на таблицу (резервный вариант)
        table = soup.find('div', class_='table-body')
        if table:
            first_row = table.find('div', class_='row')
            if first_row:
                price_col = first_row.find('div', class_='col-price')
                if price_col:
                    return driver.current_url, price_col.text.strip()

        print("Карты не найдены на странице.")
        return None, None

    except Exception as e:
        print(f"Ошибка Selenium: {e}")
        return None, None
    finally:
        # Всегда закрываем браузер в конце
        driver.quit()