import pandas as pd
import re

def clean_phone_number(phone):
    """
    Очищает номер телефона, оставляя только цифры в формате +9XXXXXXXXX
    Удаляет лишние нули в конце (максимальная длина 12 цифр после +9)
    """
    if pd.isna(phone) or not str(phone).strip():
        return None
    
    # Извлекаем все цифры из строки
    phone_str = str(phone)
    digits = re.sub(r'\D', '', phone_str)  # Удаляем всё, кроме цифр
    
    # Проверяем, что номер начинается с 9 и содержит цифры
    if digits.startswith('9') and len(digits) > 0:
        # Обрезаем до 12 цифр максимум (можно изменить на нужную длину)
        clean_num = digits[:12]
        # Удаляем лишние нули в конце (но оставляем минимум 10 цифр)
        clean_num = clean_num.rstrip('0')
        if len(clean_num) < 12:  # Минимальная длина номера
            clean_num = digits[:12]  # Берем первые 10 цифр если после удаления нулей слишком короткий
        return f"+{clean_num}"
    return None

# Загрузка файла
file_path = 'OAE_FULL_1_phones.xlsx'
df = pd.read_excel(file_path)

# Обработка номеров
phone_column = 'Телефон'
df[phone_column] = df[phone_column].apply(clean_phone_number)

# Удаляем строки с некорректными номерами
df_cleaned = df.dropna(subset=[phone_column])

# Сохраняем результат
output_path = 'OAE_FULL_1_phones_2.xlsx'
df_cleaned.to_excel(output_path, index=False)

print("Исправленные номера:")
print(df_cleaned[[df_cleaned.columns[0], phone_column]].head(20).to_string(index=False))