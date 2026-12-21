from datetime import datetime
def monitor(i_list, i_max):
    for i in i_list:
        if i > i_max:
            print("!!! АВАРИЯ !!!")
            return "сейчас", i 
    return None, None

n = int(input("Сколько замеров? "))
i_list = [float(input(f"Замер {k+1}: ")) for k in range(n)]
i_max = float(input("Макс. ток (А): "))

now = datetime.now()
t, cur = monitor(i_list, i_max)
if t is not None:
    print(f"Сработало: {now}, ток {cur} А")
else:
    print("Всё в норме")