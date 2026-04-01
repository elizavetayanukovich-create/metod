def grep_with_context(filename, patterns):
    if isinstance(patterns, str):
        patterns = [patterns]
    try:
        with open(filename, 'r') as file:
            lines = file.readlines()
    except FileNotFoundError:
        return FileNotFoundError
    i = 0
    while i < len(lines):
        line = lines[i]
        if any(pattern in line for pattern in patterns):
            yield line
            i += 1
            while i < len(lines) and lines[i].startswith((' ', '\t')):
                yield lines[i]
                i += 1
        else:
            i += 1


patterns_map = {
    '1': ('[INFO]', 'INFO'),
    '2': ('[WANRNING]', 'WANRNING'),
    '3': ('[ERROR]', 'ERROR')
}

print('Выберите типы сообщений для поиска:')
print('1 - INFO')
print('2 - WANRNING')
print('3 - ERROR')
print('0 - ВСЕ типы')
print('(можно ввести несколько номеров через пробел, например: 1 3)')

user_input = input('\nВаш выбор: ').strip()

if user_input == '0':
    selected_patterns = [p[0] for p in patterns_map.values()]
    print(f'\nВыбраны все типы сообщений')
else:
    choices = user_input.split()
    selected_patterns = []

    for choice in choices:
        if choice in patterns_map:
            selected_patterns.append(patterns_map[choice][0])
        else:
            print(f'Неверный выбор: {choice}. Используйте 1, 2, 3 или 0')
            exit()

    if not selected_patterns:
        print('Не выбрано ни одного типа')
        exit()

    selected_names = [patterns_map[ch][1] for ch in choices if ch in patterns_map]
    print(f'\nВыбраны типы: {", ".join(selected_names)}')

for line in grep_with_context('info.txt', selected_patterns):
    print(line)
