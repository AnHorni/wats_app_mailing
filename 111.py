import openpyxl

def filter_excel_file(input_file, output_file):
    """
    Удаляет строки, где в 3-ем столбце номер не начинается с 90 или +90.
    Сохраняет результат в новый файл.
    """
    # Загружаем книгу Excel
    wb = openpyxl.load_workbook(input_file)
    ws = wb.active  # Активный лист

    # Собираем индексы строк для удаления (с конца, чтобы не сбивать нумерацию)
    rows_to_delete = []
    for row in range(ws.max_row, 0, -1):  # Идём снизу вверх
        cell_value = ws.cell(row=row, column=3).value
        if cell_value is None:
            continue  # Пропускаем пустые ячейки
        
        # Проверяем, начинается ли значение с 90 или +90
        str_value = str(cell_value)
        if not (str_value.startswith('90') or str_value.startswith('+90')):
            rows_to_delete.append(row)

    # Удаляем строки
    for row in rows_to_delete:
        ws.delete_rows(row)

    # Сохраняем в новый файл
    wb.save(output_file)
    print(f"Файл обработан и сохранён как {output_file}")

# Пример использования
input_file = "111.xlsx"  # Исходный файл
output_file = "1112.xlsx"  # Файл после обработки

filter_excel_file(input_file, output_file)