import csv
input_file = 'gdp_data.csv'
output_file = 'gdp_usa_results.csv'
gdp_data_list = []
min_gdp = float('inf')
max_gdp = float('-inf')
min_year = ''
max_year = ''
print(f"Обробка файлу: {input_file}")
try:
    with open(input_file, mode='r', encoding='utf-8', newline='') as csvfile:
        reader = csv.DictReader(csvfile, delimiter=',')
        usa_row = None
        for row in reader:
            if row['Country Name'] == 'United States':
                usa_row = row
                break
        if usa_row:
            print(f"Знайдено дані для: {usa_row['Country Name']} ({usa_row['Series Name']})")
            print("\nВміст .csv файлу (1991-2019)")
            for key, value in usa_row.items():
                if '[YR' in key:
                    year = key.split(' ')[0]
                    if '1991' <= year <= '2019':
                        try:
                            gdp = float(value)
                            gdp_data_list.append({'year': year, 'gdp': gdp})
                            print(f"{year}: {gdp:.2f} US$")
                            if gdp < min_gdp:
                                min_gdp = gdp
                                min_year = year           
                            if gdp > max_gdp:
                                max_gdp = gdp
                                max_year = year
                                
                        except (ValueError, TypeError):
                            print(f"{year}: N/A дані відсутні")
        else:
            print(f"Рядок 'United States' не знайдено у файлі {input_file}.")
except FileNotFoundError:
    print(f"Файл '{input_file}' не знайдено")
except Exception as e:
    print(f"Помилка при читанні файлу: {e}")
if min_year and max_year:
    print("\nРезультати аналізу (Min/Max)")
    print(f"Найнижчий ВВП: {min_gdp:.2f} US$ (Рік: {min_year})")
    print(f"Найвищий ВВП:  {max_gdp:.2f} US$ (Рік: {max_year})")
    try:
        with open(output_file, mode='w', encoding='utf-8-sig', newline='') as result_file:
            writer = csv.writer(result_file, delimiter=';')
            writer.writerow(['Показник', 'Рік', 'Значення (current US$)'])
            writer.writerow(['Найнижчий ВВП на душу населення', min_year, min_gdp])
            writer.writerow(['Найвищий ВВП на душу населення', max_year, max_gdp]) 
            print(f"\nРезультати успішно записано у файл'{output_file}'.")
    except IOError:
        print(f"Не вдалося записати дані у файл'{output_file}'.")
    except Exception as e:
        print(f"Помилка при записі файлу:{e}")
else:
    print("\nНе вдалося знайти дані для аналізу. Файл результатів не створено")