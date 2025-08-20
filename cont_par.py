import os
import time
import openpyxl
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Конфигурация
CHROME_DRIVER_PATH = r"C:\Users\user\Desktop\Table_scr\chromedriver-win64\chromedriver.exe"
USER_DATA_DIR = r"C:\Users\user\AppData\Local\Google\Chrome\User Data\WhatsAppBot"
EXCEL_PATH = r"C:\Users\user\Desktop\Table_scr\Contact_pars\Stamb_Comleated_688_otpr_Full_1.xlsx"
FIRST_ROW = 2  # Первая строка с данными
LAST_ROW = 688  # Последняя строка с данными
WAIT_TIMEOUT = 15  # Увеличенный таймаут ожидания


def wait_enter(prompt):
    print(f"\n{prompt}")
    input("Нажмите Enter в этой консоли, чтобы продолжить...")


def init_driver():
    options = webdriver.ChromeOptions()
    options.add_argument(f"user-data-dir={USER_DATA_DIR}")
    options.add_argument("--disable-notifications")
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    service = Service(executable_path=CHROME_DRIVER_PATH)
    return webdriver.Chrome(service=service, options=options)


def get_excel_data(file_path, row):
    try:
        wb = openpyxl.load_workbook(file_path)
        sheet = wb.active

        # Получаем текст с проверкой
        text_cell = sheet[f'A{row}']
        text = f"1{text_cell.value}" if text_cell.value else "1"

        # Получаем номер телефона с проверкой
        phone_cell = sheet[f'B{row}']
        if phone_cell.value is None:
            print(f"Строка {row}: Пустая ячейка с номером телефона")
            return None, None

        phone = str(phone_cell.value).strip()
        # Оставляем только цифры
        phone = ''.join(filter(str.isdigit, phone))

        if len(phone) < 5:
            print(f"Строка {row}: Номер слишком короткий - '{phone}'")
            return None, None

        print(f"Строка {row}: Прочитаны данные - Текст: '{text}', Телефон: '{phone}'")
        wb.close()
        return text, phone
    except Exception as e:
        print(f"Ошибка при чтении Excel (строка {row}): {e}")
        return None, None


def clear_input_field(driver, xpath):
    try:
        field = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.XPATH, xpath)))
        field.send_keys(Keys.CONTROL + "a")
        field.send_keys(Keys.DELETE)
        print("✓ Поле успешно очищено")
        return True
    except Exception as e:
        print(f"! Не удалось очистить поле: {str(e)}")
        return False


def click_button(driver, xpath, description, timeout=WAIT_TIMEOUT):
    try:
        button = WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable((By.XPATH, xpath)))
        ActionChains(driver).move_to_element(button).click().perform()
        print(f"✓ {description} нажата")
        return True
    except Exception as e:
        print(f"! Не удалось нажать кнопку ({description}): {str(e)}")
        return False


def input_text(driver, xpath, text, description, timeout=WAIT_TIMEOUT):
    try:
        field = WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((By.XPATH, xpath)))

        # Дополнительная проверка, что поле доступно для ввода
        if not field.is_displayed() or not field.is_enabled():
            print(f"! Поле {description} недоступно для ввода")
            return False

        field.clear()
        field.send_keys(text)

        # Проверка, что текст действительно введен
        entered_text = field.get_attribute('value') if field.get_attribute('value') else field.text
        if entered_text != text:
            print(f"! Введенный текст не совпадает с ожидаемым: '{entered_text}' != '{text}'")
            return False

        print(f"✓ Текст '{text[:15]}...' успешно введен в поле ({description})")
        return True
    except Exception as e:
        print(f"! Не удалось ввести текст в поле ({description}): {str(e)}")
        return False


def perform_initial_sequence(driver):
    """Выполняет начальную последовательность действий с проверками"""
    steps = [
        ("/html/body/div[1]/div/div/div[3]/div/div[3]/header/header/div/span/div/div[1]/button", "Новый чат"),
        ("/html/body/div[1]/div/div/div[3]/div/div[2]/div[1]/span/div/span/div/div[2]/div[1]/div[2]/div[1]/div/div[1]/div/span", "Новый контакт"),
        ("/html/body/div[1]/div/div/div[3]/div/div[2]/div[1]/span/div/span/div/div/div/div[3]/div[2]/div/div/div[1]/div/div[2]/div/div/div", "Страна: Россия +7"),
    ]

    for xpath, desc in steps:
        if not click_button(driver, xpath, desc):
            return False

    # Ввод кода страны с проверкой
    search_xpath = "/html/body/div[1]/div/div/div[1]/div/div[2]/div/div[1]/div/div[2]/div/div/p"
    if not input_text(driver, search_xpath, "90", "Поиск страны"):
        return False

    # Выбор Турции с проверкой
    turkey_xpath = "/html/body/div[1]/div/div/div[1]/div/div[2]/div/div[2]/div/div/div/div/div/div/button/div/div/div[2]/div[1]/div/div"
    if not click_button(driver, turkey_xpath, "Выбор Турции"):
        return False

    return True


def try_final_step(driver, text, phone):
    """Улучшенная функция вставки данных с надежными проверками"""
    # Обновленные локаторы с data-testid
    NAME_FIELD_XPATH = "/html/body/div[1]/div/div/div[3]/div/div[2]/div[1]/span/div/span/div/div/div/div[1]/div[2]/div/div[2]/div[3]/div/div/p"
    PHONE_FIELD_XPATH = "/html/body/div[1]/div/div/div[3]/div/div[2]/div[1]/span/div/span/div/div/div/div[3]/div[2]/div/div/div[2]/div[2]/div/div/form/input"
    SUBMIT_BUTTON_XPATH = "//div[@role='button']//span[text()='Создать']"

    print(f"\nПопытка вставить данные: Имя='{text}', Телефон='{phone}'")

    # 1. Ввод имени контакта
    try:
        name_field = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, NAME_FIELD_XPATH)))

        # Очистка поля (3 разных способа для надежности)
        name_field.send_keys(Keys.CONTROL + "a")
        name_field.send_keys(Keys.DELETE)
        name_field.clear()

        # Медленный ввод символов (имитация ручного ввода)
        for char in text:
            name_field.send_keys(char)
            time.sleep(0.1)  # Небольшая пауза между символами

        # Проверка введенного текста
        entered_text = name_field.text
        if entered_text != text:
            print(f"! Ошибка: введенный текст '{entered_text}' не совпадает с ожидаемым '{text}'")
            return False
        print("✓ Имя успешно введено")
    except Exception as e:
        print(f"! Ошибка ввода имени: {str(e)}")
        return False

    # 2. Ввод номера телефона
    try:
        phone_field = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, PHONE_FIELD_XPATH)))

        # Очистка поля
        phone_field.send_keys(Keys.CONTROL + "a")
        phone_field.send_keys(Keys.DELETE)
        phone_field.clear()

        # Ввод номера по одной цифре
        for digit in phone:
            phone_field.send_keys(digit)
            time.sleep(0.1)

        # Проверка введенного номера
        entered_phone = phone_field.get_attribute('value')
        if entered_phone != phone:
            print(f"! Ошибка: введенный номер '{entered_phone}' не совпадает с ожидаемым '{phone}'")
            return False
        print("✓ Номер успешно введен")
    except Exception as e:
        print(f"! Ошибка ввода номера: {str(e)}")
        return False

    # 3. Нажатие кнопки подтверждения
    try:
        submit_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, SUBMIT_BUTTON_XPATH)))

        # Двойное нажатие для надежности
        submit_button.click()
        time.sleep(0.5)
        submit_button.click()

        # Проверка успешного создания
        WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.XPATH, "//div[contains(text(), 'Чат с контактом создан')]")))
        print("✓ Контакт успешно создан")
        return True
    except Exception as e:
        print(f"! Ошибка при создании контакта: {str(e)}")
        return False

def main():
    # Проверка файла перед началом работы
    try:
        wb = openpyxl.load_workbook(EXCEL_PATH)
        sheet = wb.active
        print(f"\nПроверка файла Excel:")
        print(f"Всего строк: {sheet.max_row}, столбцов: {sheet.max_column}")
        print(f"Пример данных (строка 2): A='{sheet['A2'].value}', B='{sheet['B2'].value}'")
        wb.close()
    except Exception as e:
        print(f"! Ошибка проверки файла Excel: {e}")
        wait_enter("Нажмите Enter для выхода...")
        return

    driver = init_driver()
    if not driver:
        wait_enter("Не удалось инициализировать браузер")
        return

    try:
        print("\nОткрываем WhatsApp Web...")
        driver.get("https://web.whatsapp.com/")
        wait_enter("Авторизуйтесь и нажмите Enter, когда WhatsApp будет готов")

        current_row = FIRST_ROW
        success_count = 0
        failed_count = 0

        while current_row <= LAST_ROW:
            print(f"\n--- Обработка строки {current_row} ---")
            text, phone = get_excel_data(EXCEL_PATH, current_row)

            if not phone:
                print("Пропускаем строку из-за проблем с данными")
                failed_count += 1
                current_row += 1
                continue

            if not perform_initial_sequence(driver):
                print("! Пропускаем из-за ошибки в начальных шагах")
                failed_count += 1
                current_row += 1
                continue

            if try_final_step(driver, text, phone):
                success_count += 1
            else:
                failed_count += 1

            current_row += 1
            time.sleep(3)  # Увеличенная пауза между контактами

        print("\n=== Итоги обработки ===")
        print(f"Успешно: {success_count}")
        print(f"Не удалось: {failed_count}")
        print(f"Всего обработано: {success_count + failed_count} из {LAST_ROW - FIRST_ROW + 1}")

    except Exception as e:
        print(f"! Критическая ошибка: {str(e)}")
    finally:
        driver.quit()
        wait_enter("Нажмите Enter для закрытия программы")


if __name__ == "__main__":
    main()