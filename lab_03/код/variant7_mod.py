# variant7_mod.py
# Модуль для анализа логов АСУ ТП

def extract_errors(log_lines):
    """Оставляет только строки с ERROR."""
    errors = []
    for line in log_lines:
        if 'ERROR' in line:
            errors.append(line)
    return errors


def get_error_codes(log_lines):
    """Собирает уникальные коды ошибок в set."""
    codes = set()
    for line in log_lines:
        if 'ERROR' in line:
            code = line.split('ERROR')[1].split(']')[0].strip()
            codes.add(code)
    return codes


def get_recent_logs(log_lines, count=5):
    """Возвращает последние count записей в обратном порядке."""
    return log_lines[-count:][::-1]


if __name__ == '__main__':
    test = ['[INFO] System start',
            '[ERROR 404] Sensor missing',
            '[WARN] Low battery',
            '[ERROR 500] PLC disconnect',
            '[ERROR 404] Sensor missing']
    print(extract_errors(test))
    print(get_error_codes(test))
    print(get_recent_logs(test, 3))