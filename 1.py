import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
import pyautogui
import pyperclip
import win32gui
import win32con

# Настройки браузера
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("--disable-infobars")
chrome_options.add_argument("--disable-notifications")
service = Service(ChromeDriverManager().install())

# Глобальная переменная для отслеживания повторяющихся ошибок
error_counter = 0

def bring_window_to_front(window_title):
    """Принудительно выводит окно на передний план"""
    try:
        window = win32gui.FindWindow(None, window_title)
        win32gui.SetForegroundWindow(window)
        win32gui.ShowWindow(window, win32con.SW_RESTORE)
    except:
        pass

def copy_phone():
    """Оптимизированное копирование номера"""
    try:
        # Очистка буфера
        pyperclip.copy('')
        time.sleep(0.2)
        
        # Выделение области
        pyautogui.moveTo(200, 470)
        pyautogui.mouseDown()
        pyautogui.moveTo(450, 470, duration=0.1)
        pyautogui.mouseUp()
        time.sleep(0.2)
        
        # Копирование (3 попытки)
        for _ in range(3):
            pyautogui.hotkey('ctrl', 'c')
            time.sleep(0.3)
            phone = pyperclip.paste().strip()
            if phone: return phone
            
        # Альтернативный метод
        pyautogui.rightClick()
        time.sleep(0.1)
        pyautogui.press('down')
        time.sleep(0.1)
        pyautogui.press('enter')
        time.sleep(0.3)
        phone = pyperclip.paste().strip()
        return phone if phone else "Не скопирован"
        
    except Exception as e:
        print(f"Ошибка копирования: {e}")
        return "Не скопирован"

def get_phone(driver, hotel_name):
    global error_counter
    
    try:
        print(f"\nОбработка: {hotel_name}")
        
        # Принудительно выводим окно на передний план
        bring_window_to_front("Яндекс.Карты - Chrome")
        
        # Поиск отеля
        driver.get("https://yandex.ru/maps")
        time.sleep(1)
        
        # Ввод названия
        search_input = driver.find_element(By.CLASS_NAME, "input__control")
        search_input.clear()
        search_input.send_keys(hotel_name + Keys.RETURN)
        time.sleep(2)
        
        # Флаги для отслеживания способа клика
        method_used = None  # 'selenium' или 'coordinates'
        
        # Попытка 1: Клик через Selenium
        try:
            first_result = driver.find_element(By.CSS_SELECTOR, ".search-business-snippet-view")
            first_result.click()
            method_used = 'selenium'
            time.sleep(1)
        except Exception as e:
            print(f"Способ 1 не сработал: {str(e)}")
        
        # Попытка 2: Клик по координатам (если первая не удалась)
        if not method_used:
            print("Пробуем способ 2 - клик по координатам")
            try:
                pyautogui.click(x=119, y=402)
                method_used = 'coordinates'
                time.sleep(1)
            except Exception as e:
                print(f"Способ 2 не сработал: {str(e)}")
                return "Ошибка: не удалось выбрать отель"
        
        # Если клик успешен, продолжаем
        if method_used:
            # Активация окна нужна только при клике через Selenium
            if method_used == 'selenium':
                pyautogui.click(x=506, y=243)
                time.sleep(0.5)

            # Клик по кнопке телефона
            phone_clicked = False
            try:
                phone_button = driver.find_element(By.CSS_SELECTOR, ".business-contacts-view__phone-button")
                phone_button.click()
                phone_clicked = True
            except:
                print("Не удалось найти кнопку телефона через Selenium")
            
            if not phone_clicked:
                try:
                    print("Пробуем клик по координатам кнопки телефона")
                    pyautogui.click(x=422, y=502)
                    phone_clicked = True
                except Exception as e:
                    print(f"Не удалось кликнуть по кнопке телефона: {str(e)}")
            
            if phone_clicked:
                time.sleep(0.5)
                # Копирование номера
                phone = copy_phone()
                
                # Обработка случая "Не скопирован"
                if phone == "Не скопирован":
                    error_counter += 1
                    print(f"Счётчик ошибок: {error_counter}")
                    
                    # Если 4 ошибки подряд - выполняем специальный клик
                    if error_counter >= 4:
                        print("Выполняем корректирующий клик по координатам (1150, 504)")
                        pyautogui.click(x=1150, y=504)
                        time.sleep(1)
                        # Пробуем скопировать снова после клика
                return phone if phone else "Не скопирован"
            else:
                return "Ошибка: не удалось нажать кнопку телефона"
        else:
            return "Ошибка: не удалось выбрать отель"
            
    except Exception as e:
        return f"Критическая ошибка: {str(e)}"

def main():
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    try:
        # Тестовый прогон
        test_result = get_phone(driver, "Center Cave House")
        print(f"Тест: {test_result}")

        # Основной цикл
        hotels_df = pd.read_excel("OAE_FULL_1.xlsx")
        results = []
        total_hotels = len(hotels_df)
        
        for index, hotel in enumerate(hotels_df.iloc[:, 0].tolist(), 1):
            print(f"\n[Обработка отеля {index}/{total_hotels}]")
            phone = get_phone(driver, hotel)
            results.append({"Отель": hotel, "Телефон": phone})
            print(f"Результат: {phone}")
            time.sleep(1)
            
        # Сохранение
        pd.DataFrame(results).to_excel("OAE_FULL_1_phones.xlsx", index=False)
        print(f"\nГотово! Обработано {total_hotels} отелей. Данные сохранены")
            
    finally:
        driver.quit()

if __name__ == "__main__":
    # Настройки pyautogui
    pyautogui.PAUSE = 0.1
    pyautogui.FAILSAFE = False
    
    print("Запуск автоматизации...")
    main()