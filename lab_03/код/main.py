# main.py
# Вариант 7. Анализ логов АСУ ТП

import sys
from variant7_mod import extract_errors, get_error_codes, get_recent_logs

if len(sys.argv) > 1:
    count = int(sys.argv[1])
else:
    count = 3

logs = ['[INFO] System start',
        '[ERROR 404] Sensor missing',
        '[WARN] Low battery',
        '[ERROR 500] PLC disconnect',
        '[ERROR 404] Sensor missing']

errors = extract_errors(logs)
codes = get_error_codes(logs)
recent = get_recent_logs(logs, count)

print("=== АНАЛИЗАТОР ЛОГОВ АСУ ТП ===")
print("Аварийные события:", len(errors))
print("Уникальные коды ошибок (set):", codes)
print("Свежие логи (срез [-" + str(count) + ":][::-1]):", recent)