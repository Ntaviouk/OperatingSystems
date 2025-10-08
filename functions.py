# functions.py


import os
import pygame
import winreg
from tkinter import messagebox, scrolledtext
import tkinter as tk
import requests
from PIL import Image, ImageDraw, ImageFont
import tkinter as tk
from PIL import Image, ImageTk
import hashlib
import time
import threading
from tkinter import ttk
import random
import matplotlib.pyplot as plt
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

def get_stored_password_hash():
    """Зчитує хеш пароля із зовнішнього файлу."""
    try:
        with open("password_hash.txt", "r") as file:
            return file.read().strip()
    except FileNotFoundError:
        return None

def check_password_hash(entered_password, stored_hash):
    """Перевіряє, чи введений пароль відповідає хешу."""
    entered_hash = hashlib.sha256(entered_password.encode()).hexdigest()
    return entered_hash == stored_hash

def password_window():
    """Вікно для перевірки пароля."""
    stored_hash = get_stored_password_hash()
    if not stored_hash:
        print("Хеш пароля не знайдено! Створіть файл password_hash.txt із хешем пароля.")
        return

    def check_password():
        entered_password = password_entry.get()
        if check_password_hash(entered_password, stored_hash):
            password_screen.destroy()  # Закриваємо вікно пароля
            main_window()  # Відкриваємо основне вікно
        else:
            error_label.config(text="Неправильний пароль! Спробуйте ще раз.")

    # Вікно для введення пароля
    password_screen = tk.Tk()
    password_screen.title("Авторизація")
    password_screen.geometry("300x200")

    tk.Label(password_screen, text="Введіть пароль:", font=("Arial", 14)).pack(pady=10)
    password_entry = tk.Entry(password_screen, show="*", font=("Arial", 14))
    password_entry.pack(pady=10)

    submit_button = tk.Button(password_screen, text="Увійти", command=check_password)
    submit_button.pack(pady=10)

    error_label = tk.Label(password_screen, text="", fg="red")
    error_label.pack()

    password_screen.mainloop()

def toggle_music(event):
    """Зупинка або запуск музики з того ж місця."""
    global paused
    if not paused:  # Якщо музика грає
        pygame.mixer.music.pause()  # Призупиняємо музику
        paused = True
    else:  # Якщо музика зупинена
        pygame.mixer.music.unpause()  # Продовжуємо музику з того ж місця
        paused = False

def main_window():  
    
    """Основне вікно програми."""
    global paused, paused_time
    paused = False
    paused_time = 0

    # Ініціалізація модуля pygame для роботи з музикою
    pygame.mixer.init()
    pygame.mixer.music.load("sound.mp3")  # Замініть на шлях до вашого аудіофайлу
    pygame.mixer.music.play(loops=-1)  # Запускаємо музику за замовчуванням
    
    # Створення основного вікна
    root = tk.Tk()
    root.title("Лука Віктор ОІ-25")
    root.geometry("10000x200")  # Оновлено для більшого вікна

    # Панель для логотипу та кнопок
    menu_frame = tk.Frame(root)
    menu_frame.pack(fill="both", expand=True, pady=10)
    
    canvas = tk.Canvas(menu_frame, width=100, height=100, bg="white")
    canvas.pack(side="left", padx=10, pady=10) 

    # Завантаження картинки
    image = Image.open("logo.jpg")  # Замініть на шлях до вашого файлу
    image = image.resize((100, 100))  # Зміна розміру зображення до 100x100
    logo_image = ImageTk.PhotoImage(image)

    # Додавання картинки на полотно
    logo = canvas.create_image(10, 10, anchor="nw", image=logo_image)
    dx, dy = 3, 3  # Параметри руху

    # Запуск анімації логотипу
    animate_logo(canvas, logo, dx, dy)

    button1 = tk.Button(menu_frame, text="Створити каталог", command=use_custom_catalog, width=20)
    button1.pack(side="left", padx=5)

    button2 = tk.Button(menu_frame, text="Робота з реєстром", command=use_registry, width=20)
    button2.pack(side="left", padx=5)

    button3 = tk.Button(menu_frame, text="Отримати API", command=web, width=20)
    button3.pack(side="left", padx=5)

    button4 = tk.Button(menu_frame, text="3D фігура", command=figure_3d, width=20)
    button4.pack(side="left", padx=5)

    button5 = tk.Button(menu_frame, text="Згенерувати зображення з текстом", command=generate, width=30)
    button5.pack(side="left", padx=5)

    button6 = tk.Button(menu_frame, text="Показати багатопочність", command=threads, width=20)
    button6.pack(side="left", padx=5)
    
    # Прив'язка клавіш до функцій
    root.bind("1", lambda event: use_custom_catalog())
    root.bind("2", lambda event: use_registry())
    root.bind("3", lambda event: web())
    root.bind("4", lambda event: figure_3d())
    root.bind("5", lambda event: generate())
    root.bind("6", lambda event: threads())
    
    # Прив'язка правої кнопки миші до функції toggle_music
    root.bind("<Button-3>", toggle_music)  # Подія "права кнопка миші"
    # Запуск головного циклу
    root.mainloop()


def animate_logo(canvas, logo, dx, dy):
    """Анімація логотипу: рух і обертання картинки."""
    # Зчитуємо позицію логотипу
    x1, y1, x2, y2 = canvas.bbox(logo)

    # Зміна напрямку руху при досягненні меж полотна
    if x1 <= 0 or x2 >= 500:  # Оновлено для ширини 500
        dx = -dx
    if y1 <= 0 or y2 >= 300:  # Оновлено для висоти 300
        dy = -dy
    
    # Переміщуємо логотип
    canvas.move(logo, dx, dy)
    
    # Отримуємо координати для обертання
    x, y = (x1 + x2) // 2, (y1 + y2) // 2  # Центр логотипу
    
    # Обертаємо логотип (видаляємо старий і створюємо новий з обертанням)
    canvas.delete(logo)  # Видаляємо старий елемент
    angle = (canvas.angle if hasattr(canvas, "angle") else 0) + 10  # Кут обертання
    canvas.angle = angle  # Зберігаємо новий кут у canvas

    # Завантаження та обертання зображення
    rotated_image = Image.open("logo.jpg").resize((100, 100)).rotate(angle)  # Оновлення з обертанням
    logo_image_rotated = ImageTk.PhotoImage(rotated_image)
    canvas.logo_image = logo_image_rotated  # Зберігаємо об'єкт, щоб не видалявся GC
    logo = canvas.create_image(x, y, image=logo_image_rotated)
    
    # Викликаємо себе через 50 мс
    canvas.after(50, animate_logo, canvas, logo, dx, dy)



def use_custom_catalog():
    def save_to_file():
        """Зберігає текст із текстового поля у файл."""
        catalog_name = "folder"
        os.makedirs(catalog_name, exist_ok=True)

        user_text = text_entry.get("1.0", tk.END).strip()  # Отримати текст із текстового поля
        if not user_text:
            messagebox.showwarning("Попередження", "Поле тексту порожнє!")
            return

        file_path = os.path.join(catalog_name, "file.txt")
        with open(file_path, "w") as file:
            file.write(user_text + "\n")
            file.write("Це демонстраційний файл у спеціалізованому каталозі.\n")
            file.write("Тут можна зберігати ваші дані або логи.\n")
        messagebox.showinfo("Успіх", f"Файл '{file_path}' успішно створено та заповнено!")

        # Закрити вікно після запису
        input_window.destroy()

    # Створення нового вікна для введення тексту
    input_window = tk.Toplevel()
    input_window.title("Введіть вміст файлу")
    input_window.geometry("400x300")

    label = tk.Label(input_window, text="Введіть текст для запису у файл:")
    label.pack(pady=10)

    # Текстове поле для введення
    text_entry = tk.Text(input_window, width=50, height=10)
    text_entry.pack(pady=10)

    # Кнопка для збереження тексту у файл
    save_button = tk.Button(input_window, text="Зберегти", command=save_to_file)
    save_button.pack(pady=10)


def use_registry():
    def save_to_registry():
        """Зберігає користувацькі дані в реєстр."""
        key_name = key_entry.get()
        value_name = value_entry.get()
        data = data_entry.get()

        if not key_name or not value_name or not data:
            messagebox.showwarning("Попередження", "Усі поля мають бути заповнені!")
            return

        try:
            # Створюємо ключ у реєстрі
            registry_key = winreg.CreateKey(winreg.HKEY_CURRENT_USER, key_name)

            # Записуємо дані у реєстр
            winreg.SetValueEx(registry_key, value_name, 0, winreg.REG_SZ, data)

            # Читаємо дані з реєстру для перевірки
            value, reg_type = winreg.QueryValueEx(registry_key, value_name)
            messagebox.showinfo("Успіх", f"Дані успішно збережені в реєстрі!\nКлюч: {key_name}\nЗначення: {value}")

            # Закриваємо ключ реєстру
            winreg.CloseKey(registry_key)

            # Закриваємо вікно після успіху
            registry_window.destroy()
        except Exception as e:
            messagebox.showerror("Помилка", f"Помилка роботи з реєстром: {e}")

    # Створюємо вікно для введення даних
    registry_window = tk.Toplevel()
    registry_window.title("Робота з реєстром")
    registry_window.geometry("400x300")

    # Поле для введення назви ключа
    tk.Label(registry_window, text="Назва ключа:").pack(pady=5)
    key_entry = tk.Entry(registry_window, width=50)
    key_entry.insert(0, "Software\\CustomApp")  # Значення за замовчуванням
    key_entry.pack(pady=5)

    # Поле для введення назви значення
    tk.Label(registry_window, text="Назва значення:").pack(pady=5)
    value_entry = tk.Entry(registry_window, width=50)
    value_entry.insert(0, "CustomValue")  # Значення за замовчуванням
    value_entry.pack(pady=5)

    # Поле для введення даних
    tk.Label(registry_window, text="Дані:").pack(pady=5)
    data_entry = tk.Entry(registry_window, width=50)
    data_entry.insert(0, "Test Data")  # Значення за замовчуванням
    data_entry.pack(pady=5)

    # Кнопка для збереження даних
    save_button = tk.Button(registry_window, text="Зберегти в реєстр", command=save_to_registry)
    save_button.pack(pady=20)


def web():
    import json
    def fetch_api_data():
        """Отримує дані з API, вказаного користувачем, і виводить їх у відфільтрованому вигляді."""
        api_url = api_entry.get()
        if not api_url:
            messagebox.showwarning("Помилка", "Введіть адресу API!")
            return
        
        try:
            response = requests.get(api_url)
            response.raise_for_status()  # Перевірка на помилки

            # Парсинг JSON-відповіді
            data = response.json()
            
            # Виведення результатів
            result_text.delete("1.0", tk.END)  # Очистити текстове поле
            result_text.insert(tk.END, "Дані успішно отримані з API!\n")
            result_text.insert(tk.END, f"Адреса: {api_url}\n\n")

            # Аналіз і форматування отриманих даних
            if isinstance(data, list):  # Якщо це список
                result_text.insert(tk.END, "Отримано список об'єктів:\n\n")
                for i, item in enumerate(data[:5]):  # Виводимо перші 5 записів
                    result_text.insert(tk.END, f"Об'єкт #{i + 1}:\n")
                    for key, value in item.items():
                        result_text.insert(tk.END, f"  {key}: {value}\n")
                    result_text.insert(tk.END, "\n")
            elif isinstance(data, dict):  # Якщо це словник
                result_text.insert(tk.END, "Отримано об'єкт JSON:\n\n")
                for key, value in data.items():
                    result_text.insert(tk.END, f"{key}: {value}\n")
            else:
                result_text.insert(tk.END, "Отриманий формат не підтримується.\n")
        except requests.exceptions.RequestException as e:
            messagebox.showerror("Помилка", f"Помилка запиту до API: {e}")
        except json.JSONDecodeError:
            messagebox.showerror("Помилка", "Отримано неправильний формат JSON.")

    # Створення нового вікна для введення API-адреси
    api_window = tk.Toplevel()
    api_window.title("Введіть адресу API")
    api_window.geometry("600x500")

    # Поле для введення API-адреси
    tk.Label(api_window, text="Введіть адресу API:").pack(pady=5)
    api_entry = tk.Entry(api_window, width=70)
    api_entry.pack(pady=5)
    api_entry.insert(0, "https://jsonplaceholder.typicode.com/posts")  # Адреса за замовчуванням

    # Кнопка для отримання даних
    fetch_button = tk.Button(api_window, text="Отримати дані", command=fetch_api_data)
    fetch_button.pack(pady=10)

    # Поле для виведення отриманих даних
    result_text = scrolledtext.ScrolledText(api_window, width=70, height=20)
    result_text.pack(pady=10)

def play_sound():
    pygame.mixer.init()

    """Відтворює звук і відкриває вікно для зупинки."""
    try:
        pygame.mixer.music.load("example.mp3")
        pygame.mixer.music.play()

        # Створюємо нове вікно
        sound_window = tk.Toplevel()
        sound_window.title("Відтворення музики")
        sound_window.geometry("300x150")

        tk.Label(sound_window, text="Музика відтворюється").pack(pady=10)

        def stop_music():
            """Зупиняє музику і закриває вікно."""
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.stop()
            sound_window.destroy()

        stop_button = tk.Button(sound_window, text="Зупинити музику", command=stop_music, width=20)
        stop_button.pack(pady=20)

    except pygame.error as e:
        messagebox.showerror("Помилка", f"Не вдалося відтворити звук: {e}")

def generate_art(text):
    """
    Генерація простого зображення з текстом.
    """
    img = Image.new('RGB', (800, 800), color='white')
    d = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        font = ImageFont.load_default()  # Якщо немає шрифту arial, використовується стандартний

    # Додавання тексту
    d.text((100, 100), text, fill=(0, 0, 0), font=font)

    img.save('output.png')
    img.show()

def generate():
    """Відкриває вікно для введення тексту користувачем."""
    input_window = tk.Toplevel()
    input_window.title("Генерація зображення")
    input_window.geometry("400x200")

    tk.Label(input_window, text="Введіть текст для зображення:").pack(pady=10)

    # Поле для введення тексту
    text_entry = tk.Entry(input_window, width=40)
    text_entry.pack(pady=10)

    def on_generate():
        user_text = text_entry.get()
        if not user_text.strip():
            messagebox.showwarning("Помилка", "Текст не може бути порожнім!")
        else:
            generate_art(user_text)
            input_window.destroy()

    # Кнопка для генерації зображення
    generate_button = tk.Button(input_window, text="Генерувати зображення", command=on_generate)
    generate_button.pack(pady=10)



# Глобальні змінні
progress = []  # Прогрес для потоків
lock = threading.Lock()  # Для синхронізації потоків

# Функція, яка виконується в окремому потоці
def worker(thread_id):
    global progress
    for _ in range(10):  # Кожен потік виконує 10 кроків
        time.sleep(random.uniform(0.3, 1.0))  # Випадкова затримка між 0.3 і 1.0 секунди
        with lock:  # Блокування для уникнення конфліктів доступу
            progress[thread_id] += 10  # Збільшення прогресу

# Функція для оновлення гістограми
def update_histogram():
    fig, ax = plt.subplots()
    fig.suptitle("Демонстрація багатопоточності", fontsize=16)  # Заголовок вікна

    bars = ax.bar(range(len(progress)), progress, tick_label=[f"Потік {i+1}" for i in range(len(progress))])
    ax.set_ylim(0, 100)  # Максимальний прогрес - 100%

    while any(p < 100 for p in progress):  # Поки є незавершені потоки
        with lock:  # Читаємо дані під блокуванням
            for i, bar in enumerate(bars):
                bar.set_height(progress[i])  # Оновлюємо висоту стовпців
        plt.pause(0.1)  # Оновлення графіка
    plt.show()

# Функція для запуску потоків
def threads():
    global progress
    # Ініціалізація прогресу
    progress = [0, 0, 0]

    # Створюємо потоки
    thread_list = [threading.Thread(target=worker, args=(i,)) for i in range(3)]

    # Запускаємо потоки
    for thread in thread_list:
        thread.start()

    # Оновлюємо гістограму
    update_histogram()

    # Чекаємо завершення всіх потоків
    for thread in thread_list:
        thread.join()

# Координати вершин піраміди
vertices = [
    (0, 1, 0),  # Верхівка
    (-1, -1, 1),  # Ліва передня
    (1, -1, 1),  # Права передня
    (1, -1, -1),  # Права задня
    (-1, -1, -1),  # Ліва задня
]

# Грани піраміди (з текстурними координатами)
faces = [
    (0, 1, 2),  # Передня
    (0, 2, 3),  # Права
    (0, 3, 4),  # Задня
    (0, 4, 1),  # Ліва
    (1, 2, 3, 4),  # Основа
]

# Текстурні координати для граней
tex_coords = [
    [(0.5, 1), (0, 0), (1, 0)],  # Передня
    [(0.5, 1), (0, 0), (1, 0)],  # Права
    [(0.5, 1), (0, 0), (1, 0)],  # Задня
    [(0.5, 1), (0, 0), (1, 0)],  # Ліва
    [(0, 0), (1, 0), (1, 1), (0, 1)],  # Основа
]

def load_texture(image_path):
    texture_surface = pygame.image.load(image_path)
    texture_data = pygame.image.tostring(texture_surface, "RGB", True)
    width, height = texture_surface.get_size()

    glEnable(GL_TEXTURE_2D)
    texture = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, texture)
    glTexImage2D(GL_TEXTURE_2D, 0, GL_RGB, width, height, 0, GL_RGB, GL_UNSIGNED_BYTE, texture_data)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
    return texture

def draw_pyramid(texture):
    glBindTexture(GL_TEXTURE_2D, texture)

    # Малювання граней піраміди з текстурою
    glBegin(GL_TRIANGLES)
    for i, face in enumerate(faces[:-1]):
        for j, vertex in enumerate(face):
            glTexCoord2fv(tex_coords[i][j])  # Встановлення текстурних координат
            glVertex3fv(vertices[vertex])   # Встановлення вершин
    glEnd()

    # Малювання основи піраміди
    glBegin(GL_QUADS)
    for i, vertex in enumerate(faces[-1]):
        glTexCoord2fv(tex_coords[-1][i])  # Текстурні координати для основи
        glVertex3fv(vertices[vertex])    # Вершини основи
    glEnd()

def figure_3d():
    pygame.init()
    display = (800, 600)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)

    gluPerspective(45, (display[0] / display[1]), 0.1, 50.0)
    glTranslatef(0.0, 0.0, -5)

    texture = load_texture("logo.jpg")  # Замініть на шлях до вашого зображення

    x_rotation = 0
    y_rotation = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        keys = pygame.key.get_pressed()
        rotate_x = 0
        rotate_y = 0

        # Обертання тільки при натисканні клавіш
        if keys[K_LEFT]:
            rotate_y = -1
        if keys[K_RIGHT]:
            rotate_y = 1
        if keys[K_UP]:
            rotate_x = -1
        if keys[K_DOWN]:
            rotate_x = 1

        glRotatef(1, rotate_x, rotate_y, 0)

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        draw_pyramid(texture)
        pygame.display.flip()
        pygame.time.wait(10)