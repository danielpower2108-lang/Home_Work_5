import colorama

colorama.init()

print("Інтроспекція модуля colorama")


print("Вміст модуля:")
print(dir(colorama))

print("Клас Fore:")
print(dir(colorama.Fore))


print(colorama.Fore.RED + "ЧЕРВОНИЙ текст!")

# Висновок:
# Модуль colorama використовується для роботи з кольорами в консолі.
# Клас Fore відповідає за колір тексту.
# Програма успішно виводить кольоровий текст.
