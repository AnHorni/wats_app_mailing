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
EXCEL_PATH = r"C:\Users\user\Desktop\Table_scr\Contact_pars\Mald_Compleated_357_full_1.xlsx"
FIRST_ROW = 2
LAST_ROW = 357


def wait_enter(prompt):
    print(f"\n{prompt}")
    input("Нажмите Enter в этой консоли, чтобы продолжить...")


def init_driver():
    options = webdriver.ChromeOptions()
    options.add_argument(f"user-data-dir={USER_DATA_DIR}")
    options.add_argument("--disable-notifications")
    options.add_argument("--start-maximized")

    service = Service(executable_path=CHROME_DRIVER_PATH)
    return webdriver.Chrome(service=service, options=options)


def get_excel_data(file_path, row):
    try:
        wb = openpyxl.load_workbook(file_path)
        sheet = wb.active
        text = sheet[f'A{row}'].value
        phone = str(sheet[f'B{row}'].value)
        wb.close()

        # Добавляем "1" перед текстом, если он существует
        if text is not None:
            text = f"1 {text}"

        return text, phone
    except Exception as e:
        print(f"Ошибка при чтении Excel (строка {row}): {e}")
        return None, None


def clear_input_field(driver, xpath):
    try:
        field = WebDriverWait(driver, 2).until(
            EC.presence_of_element_located((By.XPATH, xpath)))
        field.send_keys(Keys.CONTROL + "a")
        field.send_keys(Keys.DELETE)
        return True
    except:
        return False


def click_button(driver, xpath, description, timeout=10):
    try:
        button = WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable((By.XPATH, xpath)))
        ActionChains(driver).move_to_element(button).click().perform()
        print(f"✓ {description} нажата")
        return True
    except Exception as e:
        print(f"! Не удалось нажать кнопку ({description}): {str(e)}")
        return False


def input_text(driver, xpath, text, description, timeout=10):
    try:
        field = WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((By.XPATH, xpath)))
        field.clear()
        field.send_keys(text)
        print(f"✓ Текст '{text}' введен в поле ({description})")
        return True
    except Exception as e:
        print(f"! Не удалось ввести текст в поле ({description}): {str(e)}")
        return False


def press_keys(driver, keys):
    try:
        ActionChains(driver).send_keys(keys).perform()
        print(f"✓ Нажаты клавиши: '{keys}'")
        return True
    except Exception as e:
        print(f"! Не удалось нажать клавиши: {str(e)}")
        return False


def perform_initial_sequence(driver):
    """Выполняет начальную последовательность действий (шаги 1-5)"""
    # 1. Нажатие "Новый чат"
    if not click_button(driver, "//*[@id='app']/div/div[3]/div/div[3]/header/header/div/span/div/div[1]/button/span",
                        "Новый чат"):
        return False

    # 2. Нажатие "Новый контакт"
    if not click_button(driver,
                        "//*[@id='app']/div/div[3]/div/div[2]/div[1]/span/div/span/div/div[2]/div[1]/div[2]/div/div/div[1]/div/span",
                        "Новый контакт", 15):
        return False

    # 3. Нажатие "Выбор страны"
    if not click_button(driver,
                        "//*[@id='app']/div/div[3]/div/div[2]/div[1]/span/div/span/div/div/div/div[3]/div[2]/div/div/div[1]/div/div[2]",
                        "Выбор страны", 5):
        return False

    # 4. Ввод "90"
    time.sleep(1)
    if not press_keys(driver, "960"):
        return False

    # 5. Выбор Турции
    try:
        WebDriverWait(driver, 2).until(
            EC.element_to_be_clickable((By.XPATH,
                                        "//*[@id='wa-popovers-bucket']/div/div[2]/div/div[2]/div/div/div/div/div/div/button/div/div/div[2]/div[1]/div/div"))).click()
        print("✓ Турция выбрана")
        return True
    except:
        print("! Не удалось выбрать Турцию")
        return False


def try_final_step(driver, text, phone):
    """Пытается выполнить финальные шаги (ввод данных и подтверждение)"""
    text_field_xpath = "/html/body/div[1]/div/div/div[3]/div/div[2]/div[1]/span/div/span/div/div/div/div[1]/div[2]/div/div[2]/div[1]/div/div/p"
    phone_field_xpath = "/html/body/div[1]/div/div/div[3]/div/div[2]/div[1]/span/div/span/div/div/div/div[3]/div[2]/div/div/div[2]/div[2]/div/div/form/input"
    final_button_xpath = "//*[@id='app']/div/div[3]/div/div[2]/div[1]/span/div/span/div/div[2]/span/div/span"

    # Очистка полей
    clear_input_field(driver, text_field_xpath)
    clear_input_field(driver, phone_field_xpath)

    # Ввод текста
    if not input_text(driver, text_field_xpath, text, "Поле для текста"):
        return False

    # Ввод номера
    if not input_text(driver, phone_field_xpath, phone, "Поле для номера"):
        return False

    # Попытка нажать финальную кнопку
    try:
        WebDriverWait(driver, 2).until(
            EC.element_to_be_clickable((By.XPATH, final_button_xpath))).click()
        print("✓ Контакт добавлен")
        return True
    except:
        print("! Финальная кнопка не найдена")
        return False


def main():
    driver = init_driver()

    try:
        print("Открываем WhatsApp Web...")
        driver.get("https://web.whatsapp.com/")

        wait_enter(
            "Пожалуйста, авторизуйтесь в браузере и нажмите Enter, когда интерфейс WhatsApp полностью загрузится")

        current_row = FIRST_ROW
        need_initial_sequence = True  # Флаг, указывающий на необходимость выполнения начальной последовательности

        while current_row <= LAST_ROW:
            text, phone = get_excel_data(EXCEL_PATH, current_row)
            if text is None or phone is None:
                current_row += 1
                continue

            if need_initial_sequence:
                if not perform_initial_sequence(driver):
                    current_row += 1
                    continue

            # Пытаемся выполнить финальные шаги
            if try_final_step(driver, text, phone):
                # Если успешно - переходим к следующей строке и сбрасываем флаг
                current_row += 1
                need_initial_sequence = True
            else:
                # Если не успешно - переходим к следующей строке без сброса флага
                current_row += 1
                need_initial_sequence = False

            time.sleep(2)

        print("\nОбработка всех строк завершена!")
        wait_enter("Нажмите Enter чтобы закрыть браузера")

    except Exception as e:
        print(f"! Критическая ошибка: {str(e)}")
        wait_enter("Нажмите Enter для закрытия браузера")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()