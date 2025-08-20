import openpyxl

# Загрузка исходной таблицы
input_file = "Greese_top_full.xlsx"  # имя исходного файла
output_file = ("Greese_top_full_2.xlsx")  # имя выходного файла

# Открываем книгу Excel
wb = openpyxl.load_workbook(input_file)
ws = wb.active  # работаем с активным листом

# Обрабатываем второй столбец (столбец B, индекс 2)
for row in ws.iter_rows(min_col=2, max_col=2):  # только столбец B
    for cell in row:
        if cell.value is not None and isinstance(cell.value, str):
            # Удаляем первые 3 символа
            cell.value = cell.value[3:]

# Сохраняем изменения в новый файл
wb.save(output_file)
print(f"Новая исправленная таблица сохранена в файл: {output_file}")