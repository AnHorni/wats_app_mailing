import pyautogui
import keyboard
import time

def perform_actions():
    # Клик по указанным координатам 
    target_x, target_y = 2200, 20
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")

    # Задержка 1 секунда между действиями
    # Нажатие Enter
    pyautogui.press('enter')
    print("Нажата клавиша Enter")
    time.sleep(1)
    # Задержка 1 секунда между действиями
    # Начальные координаты (клик и зажатие)
    start_x, start_y = 1495, 198
    pyautogui.mouseDown(start_x, start_y, button='left')  # Зажимаем ЛКМ
    print(f"Зажатие ЛКМ на координатах: ({start_x}, {start_y})")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Конечные координаты (перемещение с зажатой кнопкой)
    end_x, end_y = 2500, 198
    pyautogui.moveTo(end_x, end_y, duration=0.5)  # Плавное перемещение (0.5 сек)
    print(f"Перемещение с зажатой ЛКМ до: ({end_x}, {end_y})")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Отпускаем ЛКМ
    pyautogui.mouseUp(button='left')
    print("ЛКМ отпущена")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # РайтКлик по указанным координатам 
    target_x, target_y = 2500, 198
    pyautogui.rightClick(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 2462, 239
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")
    time.sleep(1) 
    # Задержка 1 секунда между действиями  
    # Клик по указанным координатам 
    target_x, target_y = 486, 145
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")

    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 110, 320
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 145, 243
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")
    time.sleep(1) 
    # Ввод цифр
    # Ввод цифр с инкрементом

    x=1
    numbers_to_type = str(x)
    pyautogui.write(numbers_to_type)
    print(f"Введены цифры: {numbers_to_type}")
    
    time.sleep(1)

    # Клик по указанным координатам 
    target_x, target_y = 145, 243
    pyautogui.rightClick(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")
    time.sleep(1) 

    # Клик по указанным координатам 
    target_x, target_y = 220, 389
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")

    # Комбинация Ctrl+V (вставка)
    #pyautogui.hotkey('ctrl', 'v')
    #print("Нажата комбинация Ctrl+V (вставка)")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 224, 437
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")    
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 230, 491
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")   
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Ввод цифр
    numbers_to_type = "90"
    pyautogui.write(numbers_to_type)
    print(f"Введены цифры: {numbers_to_type}")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 250, 550
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")   
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 2200, 20
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    pyautogui.press('esc')
    print("Нажата клавиша Esc")

    #pyautogui.press('left')  # Стрелка влево
    #print("Нажата стрелка ←")

    pyautogui.press('right')  # Стрелка вправо
    print("Нажата стрелка →")

    time.sleep(1) 
    # Задержка 1 секунда между действиями


    # Начальные координаты (клик и зажатие)
    start_x, start_y = 1495, 198
    pyautogui.mouseDown(start_x, start_y, button='left')  # Зажимаем ЛКМ
    print(f"Зажатие ЛКМ на координатах: ({start_x}, {start_y})")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Конечные координаты (перемещение с зажатой кнопкой)
    end_x, end_y = 2500, 198
    pyautogui.moveTo(end_x, end_y, duration=0.5)  # Плавное перемещение (0.5 сек)
    print(f"Перемещение с зажатой ЛКМ до: ({end_x}, {end_y})")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Отпускаем ЛКМ
    pyautogui.mouseUp(button='left')
    print("ЛКМ отпущена")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # РайтКлик по указанным координатам 
    target_x, target_y = 2500, 198
    pyautogui.rightClick(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 2462, 239
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")


    time.sleep(1) 
    # Задержка 1 секунда между действиями




    # Клик по указанным координатам 
    target_x, target_y = 267, 437
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")   
    time.sleep(1) 
    # Задержка 1 секунда между действиями   
    # РайтКлик по указанным координатам 
    target_x, target_y = 267, 437
    pyautogui.rightClick(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 376, 582
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")   



    # Комбинация Ctrl+V (вставка)
    #pyautogui.hotkey('ctrl', 'v')
    #print("Нажата комбинация Ctrl+V (вставка)")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 262, 438
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")  
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Нажатие Backspace
    pyautogui.press('backspace')
    print("Нажата клавиша Backspace")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Нажатие Backspace
    pyautogui.press('backspace')
    print("Нажата клавиша Backspace")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 319, 982
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")  
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 2200, 20
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    pyautogui.press('esc')
    print("Нажата клавиша Esc")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    #pyautogui.press('right')  # Стрелка вправо
    #print("Нажата стрелка →")
   
    # Задержка 1 секунда между действиям

   
    # Задержка 1 секунда между действиями
    # Начальные координаты (клик и зажатие)
    start_x, start_y = 1495, 198
    pyautogui.mouseDown(start_x, start_y, button='left')  # Зажимаем ЛКМ
    print(f"Зажатие ЛКМ на координатах: ({start_x}, {start_y})")
    
    # Задержка 1 секунда между действиями
    # Конечные координаты (перемещение с зажатой кнопкой)
    end_x, end_y = 2495, 350
    pyautogui.moveTo(end_x, end_y, duration=0.5)  # Плавное перемещение (0.5 сек)
    print(f"Перемещение с зажатой ЛКМ до: ({end_x}, {end_y})")
    
    # Задержка 1 секунда между действиями
    # Отпускаем ЛКМ
    pyautogui.mouseUp(button='left')
    print("ЛКМ отпущена")
    
    # Задержка 1 секунда между действиями
    # РайтКлик по указанным координатам 
    target_x, target_y = 2500, 198
    pyautogui.rightClick(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")
     
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 2380, 240
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 2541, 200
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Комбинация Ctrl+C (копирование)
    #pyautogui.hotkey('ctrl', 'c')
    #print("Нажата комбинация Ctrl+C (копирование)")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 685, 1000
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # РайтКлик по указанным координатам 
    target_x, target_y = 700, 1000
    pyautogui.rightClick(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")
     
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    #target_x, target_y = 870, 815
    #pyautogui.click(target_x, target_y)
    #print(f"Клик по координатам: ({target_x}, {target_y})")

    # Комбинация Ctrl+V (вставка)
    #pyautogui.hotkey('ctrl', 'v')
    #print("Нажата комбинация Ctrl+V (вставка)")
     
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    # Нажатие Enter
    # Комбинация Ctrl+V (вставка)
    #pyautogui.hotkey('ctrl', 'v')
    #print("Нажата комбинация Ctrl+V (вставка)")

    # Клик по указанным координатам 
    #pyautogui.press('enter')
    #print("Нажата клавиша Enter")
    #time.sleep(3)
    
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 730, 20
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    pyautogui.press('esc')
    print("Нажата клавиша Esc")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    # Клик по указанным координатам 
    target_x, target_y = 2200, 20
    pyautogui.click(target_x, target_y)
    print(f"Клик по координатам: ({target_x}, {target_y})")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    pyautogui.press('esc')
    print("Нажата клавиша Esc")
    time.sleep(1) 
    # Задержка 1 секунда между действиями
    #pyautogui.press('left')  # Стрелка влево90
    #print("Нажата стрелка ←")
    #time.sleep(1) 
    # Задержка 1 секунда между действиями
    pyautogui.press('left')  # Стрелка влево
    print("Нажата стрелка ←")






def main():
    print("Скрипт запущен. Для остановки нажмите F12.")
    print("----------------------------------")

    # Основной цикл
    while True:
        perform_actions()
        time.sleep(1)  # Пауза между итерациями (1 секунда)

        # Проверка нажатия F12 для выхода
        if keyboard.is_pressed('F12'):
            print("Обнаружено нажатие F12. Завершение работы...")
            break

if __name__ == "__main__":
    main()