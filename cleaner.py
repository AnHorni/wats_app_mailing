import pandas as pd

# 1. Загружаем Excel-файл
file_path = 'Mald_hotels_phones.xlsx'  # Укажите путь к вашему файлу
df = pd.read_excel(file_path)

# 2. Определяем значение, которое нужно удалить
value_to_remove = "Не скопирован"  # Замените на ваше значение

# 3. Удаляем строки, где в любом столбце встречается это значение
# Для поиска в конкретном столбце укажите его имя вместо df
#df_cleaned = df[~df.isin([value_to_remove]).any(axis=1)]

# Альтернативный вариант - удаление только из конкретного столбца:
df_cleaned = df[df['Телефон'] != value_to_remove]

# 4. Сохраняем результат
output_path = 'очищенный_файл.xlsx'  # Укажите путь для сохранения
df_cleaned.to_excel(output_path, index=False)

print(f"Удалены строки содержащие '{value_to_remove}'. Результат сохранен в {output_path}")