from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
BG_OFFWHITE = (242, 241, 237) # Молочный фон как на рефах (#F2F1ED)
PURE_WHITE = (255, 255, 255)
INK_DARK = (24, 24, 24)       # Глубокий графит (#181818)
MUTED = (110, 108, 104)       # Приглушенный серый
LINE = (195, 193, 187)        # Тонкие линии как в Nixiv
ORANGE = (255, 92, 22)        # Акцент МВЕК
BLUE = (29, 91, 255)          # Акцент МВЕУ

def get_font(size, bold=False, serif=False):
    if serif:
        candidates = ["georgiab.ttf" if bold else "georgiai.ttf", "timesbd.ttf", "DejaVuSerif-Bold.ttf"]
    else:
        candidates = [
            "arialbd.ttf" if bold else "arial.ttf",
            "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
        ]
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()

def draw_pill(draw, x, y, text, bg_color, fg_color=PURE_WHITE):
    f = get_font(15, True)
    bbox = draw.textbbox((0, 0), text, font=f)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.rounded_rectangle([x, y, x + tw + 30, y + th + 16], radius=20, fill=bg_color)
    draw.text((x + 15, y + 6), text, font=f, fill=fg_color)

# 1. BEFORE.PNG (Классический перегруженный слайд "До")
img = Image.new("RGB", (W, H), PURE_WHITE)
d = ImageDraw.Draw(img)
d.text((100, 85), "Архитектура современных информационных систем", font=get_font(30, True), fill=(0, 0, 128))
d.line([(100, 125), (920, 125)], fill=(0, 0, 128), width=2)
bullets = [
    "• Клиентская часть отвечает за взаимодействие с пользователем и отображение\n  информации на экране устройства, включая обработку событий ввода.",
    "• Серверная часть выполняет основную бизнес-логику приложения, обрабатывает\n  входящие сетевые запросы и обеспечивает безопасность данных.",
    "• База данных предназначена для структурированного хранения, быстрого поиска\n  и обеспечения целостности больших объемов информации в системе."
]
y = 175
for b in bullets:
    d.text((105, y), b, font=get_font(22), fill=(40, 40, 40))
    y += 135
img.save("before.png")

# 2. AFTER.PNG (Светлый редакционный стиль "После" в духе Nixiv + Muse)
img = Image.new("RGB", (W, H), BG_OFFWHITE)
d = ImageDraw.Draw(img)
draw_pill(d, 100, 80, "01 / АРХИТЕКТУРА СИСТЕМ", BLUE)
d.text((100, 140), "Три уровня работы", font=get_font(48, True), fill=INK_DARK)
d.text((100, 195), "веб-приложения", font=get_font(48, True, serif=True), fill=ORANGE)

cards = [
    ("01 / КЛИЕНТ", "Интерфейс и визуализация\nданных для пользователя", BLUE),
    ("02 / СЕРВЕР", "Бизнес-логика, API и\nзащита запросов", ORANGE),
    ("03 / БАЗА ДАННЫХ", "Хранение, индексация и\nбыстрая аналитика", INK_DARK)
]
for i, (t, desc, col) in enumerate(cards):
    x = 100 + i * 370
    d.rectangle([x, 290, x + 340, 590], fill=PURE_WHITE, outline=LINE, width=2)
    d.rectangle([x, 290, x + 340, 298], fill=col)
    d.text((x + 28, 330), t, font=get_font(20, True), fill=col)
    d.line([(x + 28, 370), (x + 310, 370)], fill=LINE, width=1)
    d.text((x + 28, 395), desc, font=get_font(20), fill=INK_DARK)
img.save("after.png")

# 3. SLIDE1.PNG (Инженерная схема / Алгоритм в стиле Kove)
img = Image.new("RGB", (W, H), BG_OFFWHITE)
d = ImageDraw.Draw(img)
draw_pill(d, 90, 70, "ТЕХНИЧЕСКИЕ НАУКИ · СХЕМА", BLUE)
d.text((90, 130), "Цикл обработки данных в нейросети", font=get_font(40, True), fill=INK_DARK)
steps = ["Сбор данных", "Очистка", "Обучение", "Валидация"]
for i, st in enumerate(steps):
    x = 90 + i * 285
    is_accent = (i == 2)
    fill_c = ORANGE if is_accent else PURE_WHITE
    txt_c = PURE_WHITE if is_accent else INK_DARK
    d.rectangle([x, 290, x + 245, 470], fill=fill_c, outline=INK_DARK if not is_accent else ORANGE, width=2)
    d.text((x + 26, 320), f"ШАГ 0{i+1}", font=get_font(15, True), fill=PURE_WHITE if is_accent else BLUE)
    d.text((x + 26, 365), st, font=get_font(22, True), fill=txt_c)
    if i < 3:
        d.line([(x + 250, 380), (x + 280, 380)], fill=INK_DARK, width=3)
img.save("slide1.png")

# 4. SLIDE2.PNG (Гуманитарный курс / Таймлайн в стиле Hanbok)
img = Image.new("RGB", (W, H), BG_OFFWHITE)
d = ImageDraw.Draw(img)
draw_pill(d, 90, 70, "ГУМАНИТАРНЫЙ КУРС · ХРОНОЛОГИЯ", ORANGE)
d.text((90, 130), "Эволюция графического дизайна XX века", font=get_font(40, True), fill=INK_DARK)
d.line([(90, 370), (1190, 370)], fill=INK_DARK, width=3)
eras = [("1919", "Баухаус\nФункционализм"), ("1950", "Швейцарский\nмодульный стиль"), ("1984", "Цифровая\nтипографика"), ("2020+", "Дизайн-системы\nи минимализм")]
for i, (yr, name) in enumerate(eras):
    x = 100 + i * 285
    d.ellipse([x, 356, x + 28, 384], fill=BLUE if i % 2 == 0 else ORANGE)
    d.text((x, 290), yr, font=get_font(32, True, serif=True), fill=INK_DARK)
    d.text((x, 410), name, font=get_font(20), fill=MUTED)
img.save("slide2.png")

# 5. SLIDE3.PNG (Научный доклад / Светлая инфографика с чистыми отступами)
img = Image.new("RGB", (W, H), BG_OFFWHITE)
d = ImageDraw.Draw(img)
draw_pill(d, 90, 70, "НАУЧНЫЙ ДОКЛАД · СТАТИСТИКА", BLUE)
d.text((90, 130), "Вовлеченность студентов на лекциях", font=get_font(38, True), fill=INK_DARK)
d.line([(90, 580), (1190, 580)], fill=INK_DARK, width=2)
bars = [("Текст", 130, LINE), ("Таблицы", 190, MUTED), ("Схемы", 270, BLUE), ("Инфографика", 340, ORANGE)]
for i, (lbl, h_val, col) in enumerate(bars):
    x = 150 + i * 265
    d.rectangle([x, 580 - h_val, x + 150, 580], fill=col)
    d.text((x + 30, 540 - h_val), f"+{h_val//4}%", font=get_font(24, True), fill=INK_DARK)
    d.text((x + 10, 600), lbl, font=get_font(20, True), fill=INK_DARK)
img.save("slide3.png")

# 6. SLIDE4.PNG (Физика / Формулы в духе Muse)
img = Image.new("RGB", (W, H), BG_OFFWHITE)
d = ImageDraw.Draw(img)
draw_pill(d, 90, 70, "ФИЗИКА И МАТЕМАТИКА · АКЦЕНТЫ", BLUE)
d.text((90, 130), "Закон сохранения энергии в системе", font=get_font(38, True), fill=INK_DARK)
d.rectangle([90, 240, 1190, 410], fill=PURE_WHITE, outline=BLUE, width=3)
d.text((310, 295), "E = E_кин + E_пот = const", font=get_font(48, True), fill=BLUE)
d.text((90, 460), "Визуальное выделение ключевой формулы помогает студентам\nсразу зафиксировать главную мысль слайда в конспекте.", font=get_font(22), fill=MUTED)
img.save("slide4.png")

# 7. SLIDE5.PNG (Экономика / Сравнение в духе Nixiv)
img = Image.new("RGB", (W, H), BG_OFFWHITE)
d = ImageDraw.Draw(img)
draw_pill(d, 90, 70, "ЭКОНОМИКА · СРАВНИТЕЛЬНЫЙ АНАЛИЗ", ORANGE)
d.text((90, 130), "Две модели управления проектами", font=get_font(40, True), fill=INK_DARK)
d.rectangle([90, 240, 615, 590], fill=PURE_WHITE, outline=LINE, width=2)
d.text((130, 280), "WATERFALL (Каскад)", font=get_font(26, True), fill=INK_DARK)
d.line([(130, 325), (575, 325)], fill=LINE, width=1)
d.text((130, 355), "• Жесткое ТЗ на старте\n• Последовательные этапы\n• Фиксированный бюджет", font=get_font(21), fill=MUTED)

d.rectangle([665, 240, 1190, 590], fill=PURE_WHITE, outline=ORANGE, width=2)
d.text((705, 280), "AGILE (Гибкий подход)", font=get_font(26, True), fill=ORANGE)
d.line([(705, 325), (1150, 325)], fill=LINE, width=1)
d.text((705, 355), "• Работа короткими спринтами\n• Быстрая обратная связь\n• Адаптация под изменения", font=get_font(21), fill=INK_DARK)
img.save("slide5.png")

# 8. SLIDE6.PNG (Биоинформатика / Светлая журнальная схема)
img = Image.new("RGB", (W, H), BG_OFFWHITE)
d = ImageDraw.Draw(img)
draw_pill(d, 90, 70, "БИОИНФОРМАТИКА · ЦЕПОЧКА ПРОЦЕССА", ORANGE)
d.text((90, 130), "Центральная догма молекулярной биологии", font=get_font(36, True), fill=INK_DARK)
chain = [("01 / ДНК", "Хранение кода", BLUE), ("02 / РНК", "Транскрипция", ORANGE), ("03 / БЕЛОК", "Трансляция", INK_DARK)]
for i, (title, sub, col) in enumerate(chain):
    x = 90 + i * 380
    d.rectangle([x, 260, x + 335, 540], fill=PURE_WHITE, outline=col, width=3)
    d.text((x + 32, 310), title, font=get_font(30, True), fill=col)
    d.line([(x + 32, 365), (x + 300, 365)], fill=LINE, width=1)
    d.text((x + 32, 395), sub, font=get_font(22), fill=INK_DARK)
img.save("slide6.png")

print("Готово! Все 8 слайдов обновлены в светлом журнальном стиле.")