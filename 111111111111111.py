from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import NoSuchElementException, TimeoutException
import time
import random

# Настройки
CHROME_DRIVER_PATH = r"C:\Users\user\Desktop\Scr_Rass\chromedriver-win64\chromedriver.exe"
WHATSAPP_URL = "https://web.whatsapp.com/"
MESSAGES = [
    "Would you be interested in adding a link and QR code to your website or social media, allowing guests to automatically access hotel descriptions, rooms, and services in their preferred language? (100+ languages available!)",
    "Enhance guest experience! Place a link and QR code on your site or social media so visitors can instantly explore your hotel, rooms, and services in their native language. (Supports 100+ languages!)",
    "Let guests discover your hotel effortlessly! Share a link and QR code on your platforms, enabling automatic translation of descriptions, rooms, and amenities into their language. (100+ languages supported.)",
    "Boost accessibility! Add a simple link and QR code to your website or socials—guests can view your hotel info, rooms, and services in their own language. (Works in 100+ languages!)",
    "Make it easy for international guests! Embed a link and QR code to provide instant translations of your hotel’s details, rooms, and offerings. (100+ languages available.)",
    "Want to attract global travelers? Share a link and QR code so guests can automatically read about your hotel, rooms, and services in their language. (100+ options!)",
    "Simplify communication! A link and QR code on your website or social media lets guests access hotel info in their preferred language instantly. (Supports 100+ languages.)",
    "Improve guest convenience! Offer a link and QR code for automatic translation of your hotel’s features, rooms, and services. (Compatible with 100+ languages!)",
    "Expand your reach! With a simple link and QR code, guests can explore your hotel’s details in their native language. (100+ language options available.)",
    "Engage international visitors! Place a link and QR code on your platforms, allowing guests to view hotel descriptions, rooms, and amenities in their language. (100+ languages supported!)",
]
INTERVAL_MINUTES = 20  # Ожидание между партиями
CHATS_PER_BATCH = 2  # Количество чатов в партии
WAIT_TIMEOUT = 30
SCROLL_PAUSE = 1


def initialize_driver():
    chrome_options = Options()
    chrome_options.add_argument("user-data-dir=C:\\Users\\user\\AppData\\Local\\Google\\Chrome\\User Data\\Default")
    chrome_options.add_argument("--disable-notifications")
    service = Service(executable_path=CHROME_DRIVER_PATH)
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.get(WHATSAPP_URL)
    return driver


def wait_for_login(driver):
    print("Пожалуйста, войдите в WhatsApp Web и нажмите Enter после сканирования QR-кода...")
    input()
    print("Вход выполнен, начинаем работу...")


def send_message_to_chat(driver):
    try:
        message = random.choice(MESSAGES)  # Выбираем случайное сообщение из списка
        print(f"Выбрано сообщение: {message}")  # Добавим вывод для отладки
        message_box = WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')))

        message_box.clear()
        message_box.send_keys(message)
        time.sleep(1)

        message_box.send_keys(Keys.ENTER)
        time.sleep(1)

        try:
            WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((
                    By.XPATH,
                    '//span[contains(@class, "message-out")]//div[contains(text(), "{}")]'.format(message[:20])
                ))
            )
            print("Сообщение успешно отправлено")
            return True
        except:
            try:
                send_button = WebDriverWait(driver, 5).until(
                    EC.element_to_be_clickable((By.XPATH, '//button[@aria-label="Send"]')))
                send_button.click()
                time.sleep(1)
                print("Сообщение отправлено через кнопку")
                return True
            except:
                return False
    except Exception as e:
        print(f"Ошибка при отправке сообщения: {str(e)}")
        return False


def archive_chat(driver, chat_element):
    try:
        # Правый клик по чату для открытия контекстного меню
        ActionChains(driver).context_click(chat_element).perform()
        time.sleep(1)

        # Находим и кликаем кнопку архивирования
        archive_button = WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.element_to_be_clickable((By.XPATH,
            '//div[contains(@class, "x1c4vz4f") and .//span[@data-icon="archive-refreshed"]]')))
        archive_button.click()
        time.sleep(2)
        print("Чат успешно архивирован")
        return True
    except Exception as e:
        print(f"Ошибка при архивировании чата: {str(e)}")
        return False


def process_batch(driver):
    try:
        chat_panel = WebDriverWait(driver, WAIT_TIMEOUT).until(
            EC.presence_of_element_located((By.XPATH, '//div[@id="pane-side"]')))

        # Получаем текущие чаты
        current_chats = chat_panel.find_elements(By.XPATH, './/div[@role="listitem"]')[:CHATS_PER_BATCH]

        # Сначала отправляем сообщения
        for i, chat in enumerate(current_chats, 1):
            try:
                chat.click()
                time.sleep(2)
                if send_message_to_chat(driver):
                    print(f"Сообщение отправлено в чат {i} из {len(current_chats)}")
                time.sleep(random.uniform(2, 5))
            except Exception as e:
                print(f"Ошибка при отправке сообщения в чат {i}: {str(e)}")
                continue

        # Затем архивируем эти чаты
        for i, chat in enumerate(current_chats, 1):
            try:
                print(f"Архивирование чата {i} из {len(current_chats)}")
                if archive_chat(driver, chat):
                    time.sleep(2)
                else:
                    print("Пропускаем чат из-за ошибки архивирования")
            except Exception as e:
                print(f"Ошибка при архивировании чата {i}: {str(e)}")
                continue

        print(f"Обработано чатов: {len(current_chats)}")
        return len(current_chats)

    except Exception as e:
        print(f"Ошибка обработки чатов: {str(e)}")
        return 0


def main():
    driver = None
    try:
        driver = initialize_driver()
        wait_for_login(driver)

        while True:
            start_time = time.time()

            print("\nНачало новой итерации...")
            processed = process_batch(driver)

            if processed == 0:
                print("Не удалось обработать чаты, проверьте соединение")
                time.sleep(60)
                continue

            # Ожидание до следующей итерации
            elapsed = time.time() - start_time
            wait_time = max(INTERVAL_MINUTES * 60 - elapsed, 0)
            print(f"Ожидание {INTERVAL_MINUTES} минут до следующей итерации...")
            time.sleep(INTERVAL_MINUTES * 60)

    except KeyboardInterrupt:
        print("\nРабота прервана пользователем")
    except Exception as e:
        print(f"Критическая ошибка: {str(e)}")
    finally:
        if driver:
            driver.quit()
        print("Скрипт завершил работу")


if __name__ == "__main__":
    main()