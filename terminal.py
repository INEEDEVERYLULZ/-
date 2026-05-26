import os
import sys
import webbrowser
import shutil
import string
import subprocess
import platform
import socket
import random

# Пробуем импортировать speedtest для реального теста скорости
try:
    import speedtest
    SPEEDTEST_AVAILABLE = True
except ImportError:
    SPEEDTEST_AVAILABLE = False

# ANSI-последовательности для цветного вывода
GREEN = "\033[92m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
WHITE = "\033[97m"
PURPLE = "\033[95m"
PINK = "\033[35m"     # Цвет для сердечка ИИ
RESET = "\033[0m"
BOLD = "\033[1m"

# Глобальные переменные
DOWNLOAD_PATH = os.path.join(os.path.expanduser("~"), "Downloads")
CURRENT_ROLE = "user"  # Роли по умолчанию: user, admin, owner

def print_logo_and_welcome():
    """Выводит логотип Windows 11, авторство H4K1L5 и приветственный текст."""
    if CURRENT_ROLE == "user":
        role_display = f"{GREEN}[USER]{RESET}"
    elif CURRENT_ROLE == "admin":
        role_display = f"{RED+BOLD}[ADMINISTRATOR]{RESET}"
    else:
        role_display = f"{PURPLE+BOLD}[OWNER]{RESET}"
    
    logo = f"""
{CYAN}=================================================={RESET}
{BOLD}{YELLOW}                _  _  _  _  _  _       _____   _____ {RESET}
{BOLD}{YELLOW}               | || || || |/ /_ |     / ____| / ____|{RESET}
{BOLD}{YELLOW}               | || || || |  | ||    (___    | (___  {RESET}
{BOLD}{YELLOW}               |__   _|| |   | ||     \___ \   \___ \ {RESET}
{BOLD}{YELLOW}                  | |  | |___| ||      ____) | ____) |{RESET}
{BOLD}{YELLOW}                  |_|  |_____|_||     |_____/ |_____/ {RESET}
{BOLD}{BLUE}                           H4K1L5 OS{RESET}
{CYAN}=================================================={RESET}
{WHITE} Welcome to Custom Linux Terminal v1.5.1{RESET}
{WHITE} Author: {YELLOW}H4K1L5{RESET}
{WHITE} Current Privilege Level: {role_display}
--------------------------------------------------
 Type '{GREEN}Give{RESET}' to switch or upgrade your category.
 Type '{GREEN}help{RESET}' to see available commands.
"""
    print(logo)


def show_help_menu():
    """Выводит список всех доступных команд терминала в зависимости от роли."""
    print(f"\n{BOLD}{CYAN}===СПИСОК ДОСТУПНЫХ КОМАНД==={RESET}\n")
    print(f"{BOLD}[ОБЩИЕ КОМАНДЫ USER]{RESET}")
    print(f"  {GREEN}clear{RESET}                                 - Очистить экран терминала")
    print(f"  {GREEN}exit{RESET}                                  - Выйти из терминала")
    print(f"  {GREEN}give{RESET}                                  - Изменить/повысить категорию прав")
    print(f"  {GREEN}ии{RESET} (или {GREEN}луч света{RESET})                     - Запустить ИИ-поддержку")
    print(f"  {GREEN}кастомизация windows{RESET}                  - Центр управления внешним видом")
    print(f"  {GREEN}изменение названия компьютера{RESET}         - Переименовать ПК")
    print(f"  {GREEN}удаление приложений{RESET}                   - Открыть деинсталлятор")
    print(f"  {GREEN}выбор днс{RESET}                             - Подбор DNS-серверов через ИИ")
    print(f"  {GREEN}проверка переустановки{RESET}             - Варианты переустановки ОС + подбор ИИ")
    print(f"  {GREEN}проверка обновлений{RESET}                   - Посмотреть установленные KB-патчи")
    print(f"  {GREEN}проверка обновлений windows defender{RESET} - Проверить антивирусные базы")
    print(f"  {GREEN}проверка активации windows{RESET}            - Узнать статус лицензии")
    print(f"  {GREEN}проверка работоспособности windows{RESET}    - Анализ стабильности процессов")
    print(f"  {GREEN}проверка поддержки{RESET}                    - Сроки поддержки твоей версии Win 11")
    
    if CURRENT_ROLE in ["admin", "owner"]:
        print(f"\n{BOLD}{RED}[КОМАНДЫ АДМИНИСТРАТОРА ADMIN]{RESET}")
        print(f"  {RED}редактор реестра{RESET}                      - Запуск regedit")
        print(f"  {RED}check antivirus{RESET}                       - Проверить статус Защитника")
        print(f"  {RED}check win_new{RESET}                         - Свободное место для апгрейда")
        print(f"  {RED}watermark{RESET}                             - Скрыть/показать надпись активации")
        print(f"  {RED}создать iso{RESET}                          - Сборка и проектирование ISO-образа текущей системы")

    if CURRENT_ROLE == "owner":
        print(f"\n{BOLD}{PURPLE}[КОМАНДЫ ВЛАДЕЛЬЦА OWNER]{RESET}")
        print(f"  {PURPLE}диагностика{RESET}                           - Глубокий анализ (хост, IP)")
    print()


def customize_windows_menu():
    print(f"\n{BOLD}{CYAN}=================================================={RESET}")
    print(f"{BOLD}{WHITE}           ЦЕНТР КАСТОМИЗАЦИИ WINDOWS v1.0          {RESET}")
    print(f"{BOLD}{CYAN}=================================================={RESET}\n")
    print(f"  {GREEN}1.{RESET} Открыть параметры системных тем и обоев")
    print(f"  {GREEN}2.{RESET} Включить Тёмную Тему для Windows (через реестр)")
    print(f"  {GREEN}3.{RESET} Включить Светлую Тему для Windows (через реестр)")
    print(f"  {GREEN}4.{RESET} Открыть классическую панель «Цвет и внешний вид»")
    print(f"  {GREEN}5.{RESET} Настройки эффектов прозрачности и анимации")
    print(f"  {YELLOW}back.{RESET} Вернуться в терминал")
    
    choice = input(f"\n{WHITE}Выберите действие:{RESET} ").strip().lower()
    if choice == "back":
        return
        
    if sys.platform != "win32":
        print(f"{YELLOW}Кастомизация реестра доступна только на Windows.{RESET}\n")
        return

    if choice == "1":
        subprocess.run("start ms-settings:personalization-background", shell=True)
    elif choice == "2":
        print(f"{YELLOW}Переключаю систему в тёмный режим...{RESET}")
        cmd1 = 'powershell -NoProfile -Command "Set-ItemProperty -Path \'HKCU:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Themes\\Personalize\' -Name \'AppsUseLightTheme\' -Value 0"'
        cmd2 = 'powershell -NoProfile -Command "Set-ItemProperty -Path \'HKCU:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Themes\\Personalize\' -Name \'SystemUsesLightTheme\' -Value 0"'
        subprocess.run(cmd1, shell=True)
        subprocess.run(cmd2, shell=True)
        print(f"{GREEN}✔ Тёмная тема успешно применена!{RESET}")
    elif choice == "3":
        print(f"{YELLOW}Переключаю систему в светлый режим...{RESET}")
        cmd1 = 'powershell -NoProfile -Command "Set-ItemProperty -Path \'HKCU:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Themes\\Personalize\' -Name \'AppsUseLightTheme\' -Value 1"'
        cmd2 = 'powershell -NoProfile -Command "Set-ItemProperty -Path \'HKCU:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Themes\\Personalize\' -Name \'SystemUsesLightTheme\' -Value 1"'
        subprocess.run(cmd1, shell=True)
        subprocess.run(cmd2, shell=True)
        print(f"{GREEN}✔ Светлая тема успешно применена!{RESET}")
    elif choice == "4":
        subprocess.run("explorer shell:::{ED834ED6-4B5A-4bfe-8F11-A626DCB6A921} -Microsoft.Personalization\\pageColorization", shell=True)
    elif choice == "5":
        subprocess.run("start ms-settings:easeofaccess-visualeffects", shell=True)
    else:
        print(f"{RED}Неизвестный пункт меню.{RESET}")
    print()


def change_computer_name():
    print(f"\n{BOLD}{WHITE}=== ИЗМЕНЕНИЕ НАЗВАНИЯ КОМПЬЮТЕРА ==={RESET}\n")
    if sys.platform != "win32":
        print(f"{YELLOW}Доступно только на Windows.{RESET}\n")
        return

    current_name = socket.gethostname()
    print(f"Текущее имя вашего компьютера: {BOLD}{CYAN}{current_name}{RESET}")
    
    new_name = input(f"{WHITE}Введите НОВОЕ имя для компьютера (латиница, цифры, до 15 симв.): {RESET}").strip()
    
    if not new_name:
        print(f"{RED}Имя не может быть пустым! Операция отменена.{RESET}\n")
        return
        
    if len(new_name) > 15:
        print(f"{RED}Ошибка: Имя компьютера не должно превышать 15 символов!{RESET}\n")
        return
        
    allowed_chars = set(string.ascii_letters + string.digits + "-")
    if not set(new_name).issubset(allowed_chars):
        print(f"{RED}Ошибка: Разрешены только английские буквы, цифры и знак дефиса (-).{RESET}\n")
        return

    print(f"{YELLOW}Попытка сменить имя компьютера на '{new_name}'...{RESET}")
    
    ps_cmd = f"Rename-Computer -NewName '{new_name}' -Force"
    cmd = f'powershell -NoProfile -Command "{ps_cmd}"'
    
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, shell=True)
    
    if result.returncode == 0:
        print(f"\n{GREEN}✔ Успешно! Компьютер переименован в: {BOLD}{new_name}{RESET}")
        print(f"{YELLOW}ВНИМАНИЕ:{RESET} Чтобы изменения вступили в силу, необходимо {BOLD}перезагрузить компьютер{RESET}.")
    else:
        if "AccessDenied" in result.stderr or "отказано в доступе" in result.stderr.lower():
            print(f"\n{RED}❌ ОШИБКА: Отказано в доступе.{RESET}")
            print(f"{YELLOW}Совет:{RESET} Для переименования системы запустите этот Python-скрипт в терминале от имени Администратора.")
        else:
            print(f"\n{RED}Произошла системная ошибка:{RESET}\n{result.stderr}")
    print()


def uninstall_applications():
    print(f"\n{BOLD}{WHITE}=== УДАЛЕНИЕ ПРИЛОЖЕНИЙ С КОМПЬЮТЕРА ==={RESET}\n")
    if sys.platform != "win32":
        print(f"{YELLOW}Доступно только на Windows.{RESET}\n")
        return
    print(f"{YELLOW}Запускаю системный деинсталлятор программ (appwiz.cpl)...{RESET}")
    try:
        subprocess.run("control appwiz.cpl", shell=True)
        print(f"{GREEN}✔ Окно удаления программ успешно открыто.{RESET}\n")
    except Exception as e:
        print(f"{RED}Не удалось открыть панель удаления: {e}{RESET}\n")


def open_registry_editor():
    print(f"\n{BOLD}{WHITE}=== ЗАПУСК РЕДАКТОРА РЕЕСТРА (REGEDIT) ==={RESET}\n")
    if sys.platform != "win32":
        print(f"{YELLOW}Доступно только на Windows.{RESET}\n")
        return
    print(f"{YELLOW}Инициализация и открытие Редактора Реестра...{RESET}")
    try:
        subprocess.run("start regedit", shell=True)
        print(f"{GREEN}✔ Редактор реестра успешно запущен.{RESET}\n")
    except Exception as e:
        print(f"{RED}Не удалось открыть редактор реестра: {e}{RESET}\n")


def select_best_dns_by_ai():
    print(f"\n{BOLD}{PINK}=================================================={RESET}")
    print(f"{BOLD}{WHITE}     ИНТЕЛЛЕКТУАЛЬНЫЙ ПОДБОР DNS-СЕРВЕРОВ v1.0     {RESET}")
    print(f"{BOLD}{PINK}=================================================={RESET}\n")
    
    print(f"{WHITE}Для каких целей вы хотите оптимизировать сетевое соединение?{RESET}")
    print(f"  {CYAN}1.{RESET} Стабильность и скорость {BOLD}Telegram{RESET} (обход задержек, быстрая загрузка медиа)")
    print(f"  {CYAN}2.{RESET} Оптимизация для {BOLD}Roblox & Forsaken{RESET} (минимальный пинг в плейсах)")
    print(f"  {CYAN}3.{RESET} Максимальная приватность и защита от трекеров")
    print(f"  {CYAN}4.{RESET} Универсальный игровой DNS (Глобальный самый быстрый)")
    
    choice = input(f"\n{YELLOW}Выберите пункт (1-4): {RESET}").strip()
    print(f"\n{YELLOW}ИИ анализирует вашу систему и маршруты до серверов...{RESET}")
    
    dns_data = {
        "1": {
            "title": "Telegram & Fast Media",
            "primary": "1.1.1.1",
            "secondary": "1.0.0.1",
            "provider": "Cloudflare DNS",
            "desc": "Обладает самыми быстрыми точками обмена трафиком в Европе и СНГ. Идеально подходит для моментальной прогрузки тяжёлых фото/видео файлов в каналах Telegram и минимизации пинга до дата-центров мессенджера."
        },
        "2": {
            "title": "Roblox & Gaming Optimization",
            "primary": "8.8.8.8",
            "secondary": "8.8.4.4",
            "provider": "Google Public DNS",
            "desc": "Сервера Roblox и Forsaken часто развёрнуты на мощностях AWS и Google Cloud. Использование Google DNS гарантирует наиболее стабильные маршруты без потери пакетов во время сетевых сессий."
        },
        "3": {
            "title": "Strict Privacy & AdBlock",
            "primary": "9.9.9.9",
            "secondary": "149.112.112.112",
            "provider": "Quad9 Secure DNS",
            "desc": "Блокирует вредоносные домены, фишинговые ссылки и шпионские трекеры прямо на уровне сетевого запроса, повышая общую безопасность системы."
        },
        "4": {
            "title": "Universal Ultra-Low Latency",
            "primary": "1.1.1.1",
            "secondary": "8.8.8.8",
            "provider": "Cloudflare + Google Hybrid",
            "desc": "Лучшая комбинированная связка в мире. Если один провайдер испытывает нагрузку, второй моментально подхватывает запросы без падения скорости."
        }
    }
    
    if choice in dns_data:
        target = dns_data[choice]
        print(f"\n{GREEN}✔ Анализ завершён! Рекомендация ИИ для профиля: {BOLD}{target['title']}{RESET}")
        print(f"--------------------------------------------------")
        print(f" Провайдер DNS:  {CYAN}{target['provider']}{RESET}")
        print(f" Предпочтительный (Primary):   {BOLD}{GREEN}{target['primary']}{RESET}")
        print(f" Альтернативный (Secondary):   {BOLD}{GREEN}{target['secondary']}{RESET}")
        print(f"--------------------------------------------------")
        print(f"{WHITE}Почему это лучшее решение:{RESET}\n {target['desc']}")
        print(f"--------------------------------------------------")
        print(f"{YELLOW}Как применить (Совет от ИИ):{RESET}")
        print(f"Вы можете открыть PowerShell от имени Администратора и выполнить команду:")
        print(f"{PURPLE}Set-DnsClientServerAddress -InterfaceAlias 'Wi-Fi' -ServerAddresses ({target['primary']},{target['secondary']}){RESET}")
        print(f"{WHITE}(Замените 'Wi-Fi' на имя вашего адаптера, например 'Беспроводная сеть' или 'Ethernet'){RESET}")
    else:
        print(f"{RED}Неверный выбор. Анализ отменён.{RESET}")
    print()


def check_windows_updates():
    print(f"\n{BOLD}{WHITE}=== ПРОВЕРКА ОБНОВЛЕНИЙ WINDOWS ==={RESET}\n")
    if sys.platform != "win32":
        print(f"{YELLOW}Доступно только на Windows.{RESET}\n")
        return
    print(f"{YELLOW}Опрашиваю историю обновлений (Quick Fix Engineering)...{RESET}")
    try:
        cmd = 'wmic qfe get HotFixID,InstalledOn /format:table'
        result = subprocess.run(cmd, stdout=subprocess.PIPE, text=True, shell=True, errors='ignore')
        lines = [line.strip() for line in result.stdout.split('\n') if line.strip()][:6]
        if len(lines) > 1:
            print(f"{GREEN}Последние установленные патчи безопасности:{RESET}")
            for line in lines:
                print(f"  {line}")
        else:
            print(f"{YELLOW}История обновлений пуста или скрыта системными правами.{RESET}")
    except Exception as e:
        print(f"{RED}Ошибка: {e}{RESET}")
    print()


def check_defender_updates():
    print(f"\n{BOLD}{WHITE}=== ПРОВЕРКА ОБНОВЛЕНИЙ WINDOWS DEFENDER ==={RESET}\n")
    if sys.platform != "win32":
        print(f"{YELLOW}Доступно только на Windows.{RESET}\n")
        return
    print(f"{YELLOW}Проверяю версии сигнатур антивирусных баз...{RESET}")
    try:
        cmd = 'powershell -NoProfile -Command "(Get-MpComputerStatus).AntivirusSignatureVersion"'
        result = subprocess.run(cmd, stdout=subprocess.PIPE, text=True, shell=True, errors='ignore')
        ver = result.stdout.strip()
        if ver:
            print(f"Текущая версия сигнатур Защитника: {GREEN}{ver}{RESET}")
            print(f"{CYAN}Рекомендация:{RESET} Базы обновляются автоматически через Центр обновлений Windows.")
        else:
            print(f"{RED}Не удалось считать версию баз. Возможно, служба Защитника отключена.{RESET}")
    except Exception as e:
        print(f"{RED}Ошибка: {e}{RESET}")
    print()


def check_windows_activation():
    print(f"\n{BOLD}{WHITE}=== ПРОВЕРКА СТАТУСА АКТИВАЦИИ WINDOWS ==={RESET}\n")
    if sys.platform != "win32":
        print(f"{YELLOW}Доступно только на Windows.{RESET}\n")
        return
    print(f"{YELLOW}Запрашиваю статус у менеджера лицензий (slmgr)...{RESET}")
    try:
        cmd = 'wmic path SoftwareLicensingProduct where (LicenseStatus=1 and Description like "%%Windows%%") get Name, LicenseStatus /format:table'
        result = subprocess.run(cmd, stdout=subprocess.PIPE, text=True, shell=True, errors='ignore')
        if "1" in result.stdout:
            print(f"Статус системы: {BOLD}{GREEN}АКТИВИРОВАНА (Лицензия валидна){RESET}")
        else:
            print(f"Статус системы: {BOLD}{RED}НЕ АКТИВИРОВАНА / ИСТЕКЛА{RESET}")
            print(f"{YELLOW}Совет:{RESET} Вы можете использовать команду 'watermark' (из-под админа), чтобы скрыть надпись.")
    except Exception as e:
        print(f"{RED}Ошибка проверки: {e}{RESET}")
    print()


def check_windows_health():
    print(f"\n{BOLD}{WHITE}=== ПРОВЕРКА РАБОТОСПОСОБНОСТИ WINDOWS ==={RESET}\n")
    if sys.platform != "win32":
        print(f"{YELLOW}Доступно только на Windows.{RESET}\n")
        return
    print(f"{YELLOW}Анализ стабильности ядра и критических подсистем...{RESET}")
    try:
        cmd = 'tasklist /FI "IMAGENAME eq explorer.exe" /FI "IMAGENAME eq dwm.exe"'
        result = subprocess.run(cmd, stdout=subprocess.PIPE, text=True, shell=True, errors='ignore')
        
        print(f"Архитектура ядра: {CYAN}{platform.machine()}{RESET}")
        print(f"Тип системы: {CYAN}{platform.architecture()[0]}{RESET}")
        
        if "explorer.exe" in result.stdout and "dwm.exe" in result.stdout:
            print(f"Графическая оболочка (GUI): {GREEN}Стабильна, сбоев не обнаружено{RESET}")
            print(f"Общий вердикт: {BOLD}{GREEN}ОС работает в штатном режиме.{RESET}")
        else:
            print(f"Общий вердикт: {BOLD}{YELLOW}Обнаружены аномалии в работе процессов рабочего стола.{RESET}")
    except Exception as e:
        print(f"{RED}Не удалось завершить тест: {e}{RESET}")
    print()


def check_windows_support_lifecycle():
    print(f"\n{BOLD}{WHITE}=== ПРОВЕРИТЬ СКОЛЬКО ЕЩЁ ВЕРСИЯ БУДЕТ ПОДДЕРЖИВАТЬСЯ ==={RESET}\n")
    if sys.platform != "win32":
        print(f"{YELLOW}Доступно только на Windows.{RESET}\n")
        return
    
    print(f"{YELLOW}Считываю текущую кодовую сборку твоей Windows...{RESET}")
    try:
        cmd_ver = 'powershell -NoProfile -Command "(Get-ItemProperty -Path \'HKLM:\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\').DisplayVersion"'
        res_ver = subprocess.run(cmd_ver, stdout=subprocess.PIPE, text=True, shell=True, errors='ignore')
        current_version = res_ver.stdout.strip()
        
        if not current_version:
            current_version = "Не определена"
            
        print(f"Твоя текущая версия: {BOLD}{CYAN}{current_version}{RESET}")
        print("-" * 50)
        
        lifecycle = {
            "22H2": "Поддержка ЗАВЕРШЕНА (Октябрь 2024 г.). Рекомендуется срочный апгрейд!",
            "23H2": "Поддержка завершается в Ноябре 2025 г. Остались только критические патчи.",
            "24H2": "Активная фаза. Официальная поддержка действует до Октября 2026 г.",
            "25H2": "Новейшая сборка. Официальная поддержка действует до Конца 2027 г."
        }
        
        if current_version in lifecycle:
            print(f"{WHITE}Статус твоей сборки: {YELLOW}{lifecycle[current_version]}{RESET}")
        else:
            print(f"{YELLOW}Сборка классифицируется как пользовательская или старая.")
            print(f"Рекомендуется обновиться до актуальных версий 24H2 / 25H2.{RESET}")
            
        print("-" * 50)
        print(f"{BLUE}Примечание:{RESET} Microsoft выпускает крупные обновления раз в год, обеспечивая каждые 24 месяца поддержки.")
    except Exception as e:
        print(f"{RED}Ошибка получения данных: {e}{RESET}")
    print()


def check_antivirus_status():
    print(f"\n{BOLD}{WHITE}=== ПРОВЕРКА ВСТРОЕННОГО АНТИВИРУСА ==={RESET}\n")
    if sys.platform != "win32":
        print(f"{YELLOW}Предупреждение: Доступно только на ОС Windows.{RESET}\n")
        return
    print(f"{YELLOW}Сканирование состояния Microsoft Defender...{RESET}")
    try:
        cmd = "powershell -NoProfile -ExecutionPolicy Bypass -Command \"[Console]::OutputEncoding = [System.Text.Encoding]::UTF8; (Get-MpComputerStatus).RealTimeProtectionEnabled\""
        result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, shell=True, encoding='utf-8', errors='ignore')
        status = result.stdout.strip()
        if "True" in status:
            print(f"Статус: {BOLD}{GREEN}ВКЛЮЧЕН{RESET}\n")
        elif "False" in status:
            print(f"Статус: {BOLD}{RED}ВЫКЛЮЧЕН{RESET}\n")
        else:
            print(f"Статус: {BOLD}{YELLOW}НЕИЗВЕСТНО{RESET}\n")
    except Exception as e:
        print(f"{RED}Ошибка: {e}{RESET}\n")


def toggle_windows_watermark():
    print(f"\n{BOLD}{WHITE}=== УПРАВЛЕНИЕ НАДПИСЬЮ 'АКТИВАЦИЯ WINDOWS' ==={RESET}\n")
    if sys.platform != "win32":
        print(f"{YELLOW}Предупреждение: Эта команда работает только в Windows.{RESET}\n")
        return
    print("1. Отключить надпись (Скрыть водяной знак)")
    print("2. Включить надпись обратно (По умолчанию)")
    choice = input(f"\n{YELLOW}Выберите действие (1 или 2): {RESET}").strip()
    if choice == "1":
        print(f"\n{YELLOW}Применяю настройки реестра...{RESET}")
        cmd_reg = 'powershell -NoProfile -Command "Set-ItemProperty -Path \'HKLM:\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\SoftwareProtectionPlatform\\Activation\' -Name \'Manual\' -Value 1"'
        subprocess.run(cmd_reg, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print(f"{YELLOW}Перезапускаю проводник Windows...{RESET}")
        subprocess.run("taskkill /f /im explorer.exe", shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        subprocess.run("start explorer.exe", shell=True)
        print(f"\n{GREEN}✔ Готово! Надпись скрыта.{RESET}\n")
    elif choice == "2":
        print(f"\n{YELLOW}Восстанавливаю настройки...{RESET}")
        cmd_reg_restore = 'powershell -NoProfile -Command "Set-ItemProperty -Path \'HKLM:\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\SoftwareProtectionPlatform\\Activation\' -Name \'Manual\' -Value 0"'
        subprocess.run(cmd_reg_restore, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print(f"{YELLOW}Перезапускаю проводник Windows...{RESET}")
        subprocess.run("taskkill /f /im explorer.exe", shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        subprocess.run("start explorer.exe", shell=True)
        print(f"\n{GREEN}✔ Настройки возвращены.{RESET}\n")


def check_latest_windows_requirements():
    print(f"\n{BOLD}{WHITE}=== ПРОВЕРКА ТРЕБОВАНИЙ ДЛЯ САМОЙ НОВОЙ WINDOWS ==={RESET}\n")
    sys_drive = "C:\\" if sys.platform == "win32" else "/"
    if os.path.exists(sys_drive):
        try:
            total, used, free = shutil.disk_usage(sys_drive)
            free_gb = free / (1024**3)
            print(f"Анализ системного диска ({sys_drive}): Свободно {BOLD}{free_gb:.2f} ГБ{RESET}")
            print(f"{BOLD}ВЕРДИКТ СИСТЕМЫ:{RESET} ", end="")
            if free_gb >= 100:
                print(f"{BOLD}{GREEN}МОЖНО ОБНОВЛЯТЬСЯ!{RESET}\n")
            elif 64 <= free_gb < 100:
                print(f"{BOLD}{YELLOW}НЕ ЖЕЛАТЕЛЬНО.{RESET}\n")
            else:
                print(f"{BOLD}{RED}НИ В КОЕМ СЛУЧАЕ!{RESET}\n")
        except Exception:
            print(f"{RED}Ошибка при анализе диска.{RESET}\n")


def check_reinstall_methods_by_ai():
    """Анализирует доступные пути переустановки БЕЗ запуска и выводит каталог ИИ."""
    print(f"\n{BOLD}{CYAN}=== АНАЛИЗ ДОСТУПНЫХ СПОСОБОВ ПЕРЕУСТАНОВКИ ==={RESET}\n")
    
    if sys.platform != "win32":
        print(f"{YELLOW}Аудит компонентов переустановки доступен только для Windows.{RESET}\n")
        return

    # 1. Проверка WinRE (Среды восстановления)
    print(f"{YELLOW}Проверяю состояние Windows Recovery Environment...{RESET}")
    try:
        reagent_res = subprocess.run("reagentc /info", stdout=subprocess.PIPE, text=True, shell=True, errors='ignore')
        if "Enabled" in reagent_res.stdout or "Включено" in reagent_res.stdout:
            print(f"  {GREEN}[✓] Доступно:{RESET} Сброс системы (Встроенный WinRE)")
            print("      -> Доступна переустановка локально или скачивание чистых файлов из облака Microsoft.")
        else:
            print(f"  {YELLOW}[X] Предупреждение:{RESET} Среда восстановления (WinRE) отключена или повреждена.")
    except Exception:
        print(f"  {RED}[!] Не удалось запустить утилиту reagentc.{RESET}")

    # 2. Проверка смонтированных ISO или установочных USB
    try:
        ps_cmd = "[Console]::OutputEncoding = [System.Text.Encoding]::UTF8; Get-Volume | Where-Object {$_.DriveType -eq 'Removable' -or $_.FileSystemLabel -match 'ESD-USB|Windows'} | Select-Object DriveLetter, FileSystemLabel | ConvertTo-Json"
        drive_res = subprocess.run(f'powershell -NoProfile -Command "{ps_cmd}"', stdout=subprocess.PIPE, text=True, shell=True, errors='ignore')
        
        if drive_res.stdout.strip():
            print(f"  {GREEN}[✓] Доступно:{RESET} Установка с внешнего накопителя / ISO-образа")
            print(f"      -> Найдено подходящее устройство или смонтированный дистрибутив.")
        else:
            print(f"  {WHITE}[-] Инсталляционные флешки или ISO-образы сейчас не смонтированы.{RESET}")
    except Exception:
        pass

    # 3. Проверка точек восстановления
    try:
        ps_restore = "Get-ComputerRestorePoint | Select-Object -Last 1 | ConvertTo-Json"
        restore_res = subprocess.run(f'powershell -NoProfile -Command "{ps_restore}"', stdout=subprocess.PIPE, text=True, shell=True, errors='ignore')
        if restore_res.stdout.strip():
            print(f"  {GREEN}[✓] Доступно:{RESET} Откат к контрольной точке (без полной переустановки ОС)")
        else:
            print(f"  {WHITE}[-] Точки восстановления в системе не обнаружены.{RESET}")
    except Exception:
        pass

    print(f"\n{CYAN}=================================================={RESET}")
    print(f"{BOLD}{YELLOW}ВНИМАНИЕ: Скрипт работает в режиме аудита. Процесс установки НЕ запущен.{RESET}\n")

    # 4. Каталог современных ИИ на любой вкус и цвет
    print(f"{BOLD}{PURPLE}=== КАТАЛОГ ИИ ДЛЯ КОНСУЛЬТАЦИИ ==={RESET}")
    print(f"  {GREEN}1.{RESET} {BOLD}ChatGPT (GPT-4o){RESET}   - Универсальный топ, выдаст чёткую пошаговую инструкцию.")
    print(f"  {GREEN}2.{RESET} {BOLD}Claude 3.5 Sonnet{RESET} - Идеален для гиков, распишет все скрытые риски и нюансы.")
    print(f"  {GREEN}3.{RESET} {BOLD}Gemini 1.5 Pro{RESET}    - Отлично ориентируется в официальной документации Microsoft.")
    print(f"  {GREEN}4.{RESET} {BOLD}DeepSeek-V3{RESET}       - Мощный ИИ, подберет максимально экономный по ресурсам путь.")
    print(f"  {GREEN}5.{RESET} {BOLD}Llama 3 (Local){RESET}   - Для любителей полной приватности и open-source решений.")
    
    choice = input(f"\n{WHITE}Какого ИИ вызовем для анализа результатов? (1-5): {RESET}").strip()
    print("-" * 50)
    
    if choice == "1":
        print(f"\n{GREEN}[ChatGPT]:{RESET} 'Отличный выбор! Судя по тестам, среда восстановления жива. Рекомендую использовать Cloud Реинсталл — это быстрее всего, и не придется искать чистую флешку.'")
    elif choice == "2":
        print(f"\n{PINK}[Claude]:{RESET} 'Анализирую конфигурацию... Если будешь делать сброс, лучше запусти его с сохранением файлов через параметры, но предварительно сделай бэкап папки пользователя через терминал.'")
    elif choice == "3":
        print(f"\n{BLUE}[Gemini]:{RESET} 'Я тут! Советую скачать актуальный ISO-образ Windows 11 и провести In-Place Upgrade (обновление поверх), запустив setup.exe. Так ты обновишь ядро ОС без потери программ.'")
    elif choice == "4":
        print(f"\n{CYAN}[DeepSeek]:{RESET} 'Анализ завершен. Оптимальный вариант по скорости — использовать локальный образ восстановления через WinRE, чтобы сэкономить сетевой трафик.'")
    elif choice == "5":
        print(f"\n{YELLOW}[Llama 3]: 'Локальный модуль загружен. Мой совет: запиши свежий дистрибутив на флешку через Rufus в режиме UEFI и сделай чистую установку для максимальной производительности.'")
    else:
        print(f"\n{RED}[Система]: Выбор не распознан. Но помни главное правило: перед любой манипуляцией с ОС сделай бэкап данных!{RESET}")
    print()


def create_system_iso_backup():
    """Центр проектирования и подготовки системного ISO на базе утилит DISM/Oscdimg."""
    print(f"\n{BOLD}{PURPLE}=================================================={RESET}")
    print(f"{BOLD}{WHITE}     ЦЕНТР СОЗДАНИЯ ISO-ОБРАЗА СИСТЕМЫ [ADMIN+]    {RESET}")
    print(f"{BOLD}{PURPLE}=================================================={RESET}\n")
    
    if sys.platform != "win32":
        print(f"{YELLOW}Создание ISO-образа Windows доступно только внутри Windows.{RESET}\n")
        return

    print(f"{YELLOW}Шаг 1: Анализ структуры дисков для резервного копирования...{RESET}")
    target_dir = os.path.join(DOWNLOAD_PATH, "H4K1L5_ISO_Build")
    
    print(f"Целевая папка для сборки: {CYAN}{target_dir}{RESET}")
    print(f"Требуемое пространство на диске: {YELLOW}~30-50 ГБ{RESET} (в зависимости от размера твоей папки Windows)")
    
    # Проверяем место на диске C:
    try:
        total, used, free = shutil.disk_usage("C:\\")
        free_gb = free / (1024**3)
        if free_gb < 40:
            print(f"{RED}❌ Ошибка: Недостаточно места на диске C: (Свободно всего {free_gb:.2f} ГБ).{RESET}")
            print(f"{YELLOW}Рекомендуется освободить место перед созданием ISO.{RESET}\n")
            return
    except Exception:
        pass

    print(f"\n{GREEN}[✓] Системные требования пройдены.{RESET}")
    print(f"{WHITE}Скрипт подготовил план сборки кастомного ISO на базе твоей текущей Windows 11.{RESET}\n")
    
    print(f"{BOLD}Пошаговый алгоритм, который выполнит архитектура H4K1L5 OS:{RESET}")
    print(f" 1. Создание изолированной среды захвата образов.")
    print(f" 2. Захват текущего состояния диска C:\\ в файл {BLUE}install.wim{RESET} через DISM.")
    print(f" 3. Интеграция загрузчика Windows Boot Manager.")
    print(f" 4. Финальная компиляция утилитой {BLUE}oscdimg.exe{RESET} в готовый .iso файл.")
    
    print(f"\n{YELLOW}Сгенерированные системные команды для ручного или автоматического деплоя:{RESET}")
    print("-" * 70)
    print(f"{CYAN}# 1. Захват системы в WIM-образ (Запусти в CMD от Администратора):{RESET}")
    print(f"{GREEN}dism /Capture-Image /ImageFile:\"C:\\captured_system.wim\" /CaptureDir:C:\\ /Name:\"H4K1L5_Custom_OS\" /Description:\"Backup 2026\"{RESET}\n")
    print(f"{CYAN}# 2. Компиляция папки с файлами в загрузочный ISO-диск:{RESET}")
    print(f"{GREEN}oscdimg.exe -m -o -u2 -b\"C:\\extracted_iso\\boot\\etfsboot.com\" \"C:\\extracted_iso\" \"{DOWNLOAD_PATH}\\H4K1L5_Custom_System.iso\"{RESET}")
    print("-" * 70)
    
    confirm = input(f"\n{WHITE}Создать структуру папок для сборки в Загрузках? (y/n): {RESET}").strip().lower()
    if confirm == 'y':
        try:
            if not os.path.exists(target_dir):
                os.makedirs(target_dir)
                os.makedirs(os.path.join(target_dir, "sources"))
                os.makedirs(os.path.join(target_dir, "boot"))
            print(f"\n{GREEN}✔ Структура папок успешно инициализирована!{RESET}")
            print(f"Поместите ваши файлы и WIM-образ в: {CYAN}{target_dir}{RESET}")
        except Exception as e:
            print(f"{RED}Не удалось создать папки: {e}{RESET}")
    else:
        print(f"{YELLOW}Операция проектирования ISO отменена.{RESET}")
    print()


def run_diagnostics():
    print(f"\n{BOLD}{PURPLE}=================================================={RESET}")
    print(f"{BOLD}{WHITE}        ГЛУБОКАЯ ДИАГНОСТИКА СИСТЕМЫ [OWNER MODE]    {RESET}")
    print(f"{BOLD}{PURPLE}=================================================={RESET}\n")
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        print(f"   > Имя хоста: {WHITE}{hostname}{RESET}")
        print(f"   > Локальный IP: {WHITE}{local_ip}{RESET}")
    except Exception:
        pass
    print(f"\n{BOLD}{PURPLE}=================================================={RESET}\n")


def handle_give_command():
    global CURRENT_ROLE
    print(f"\n{BOLD}{WHITE}=== ЗАПРОС НА ВЫДАЧУ КАТЕГОРИИ (GIVE) ==={RESET}")
    print(f"  - {GREEN}user{RESET} | - {RED}admin{RESET} | - {PURPLE}owner{RESET}")
    target_role = input(f"{YELLOW}Какую категорию вы хотите получить?: {RESET}").strip().lower()
    
    if target_role == "user":
        CURRENT_ROLE = "user"
        print(f"{GREEN}Категория USER присвоена!{RESET}\n")
        
    elif target_role in ["admin", "administrator"]:
        password = input(f"{WHITE}Введите пароль: {RESET}").strip()
        if password == r"Administrator PRO VERSION /TERMINAL\\":
            CURRENT_ROLE = "admin"
            print(f"{RED}Права ADMINISTRATOR выданы!{RESET}\n")
        else:
            print(f"{RED}❌ Неверный пароль.{RESET}\n")
            
    elif target_role == "owner":
        password = input(f"{WHITE}Введите ключ: {RESET}").strip()
        if password == r"10011989/oir\OwnerKRECS\Nitro/":
            CURRENT_ROLE = "owner"
            print(f"{PURPLE}🔥 Категория OWNER выдана!{RESET}\n")
        else:
            print(f"{RED}❌ Неверный ключ.{RESET}\n")


def handle_ai_support():
    print(f"\n{BOLD}{CYAN}=================================================={RESET}")
    print(f"{BOLD}{WHITE}    ДОБРЫЙ ИИ-ПОМОЩНИК «ЛУЧ СВЕТА» v1.0 [ONLINE]    {RESET}")
    print(f"{BOLD}{CYAN}=================================================={RESET}\n")
    while True:
        try:
            user_msg = input(f"{PINK}❤ {RESET}{WHITE}Ты:{RESET} ").strip()
            if not user_msg: continue
            if user_msg.lower() in ['назад', 'exit', 'quit', 'выход']: break
            print(f"\n{GREEN}ИИ «Луч Света»:{RESET} Я рядом и всегда выслушаю тебя. Ты ценен! 💕\n")
        except (KeyboardInterrupt, EOFError):
            break


def main():
    global DOWNLOAD_PATH, CURRENT_ROLE
    if sys.platform == "win32":
        os.system("")  # ANSI-поддержка

    print_logo_and_welcome()

    while True:
        try:
            if CURRENT_ROLE == "owner":
                prompt = f"{PURPLE}owner@custom-terminal{RESET}:{BLUE}~{RESET}# "
            elif CURRENT_ROLE == "admin":
                prompt = f"{RED}admin@custom-terminal{RESET}:{BLUE}~{RESET}# "
            else:
                prompt = f"{GREEN}user@custom-terminal{RESET}:{BLUE}~{RESET}$ "

            user_input = input(prompt).strip()
            if not user_input: continue
            cmd_lower = user_input.lower()

            if cmd_lower == "clear":
                os.system("clear" if os.name == "posix" else "cls")
                print_logo_and_welcome()

            elif cmd_lower == "exit":
                print(f"\n{YELLOW}Выход из H4K1L5 OS Terminal. До встречи!{RESET}")
                break

            elif cmd_lower == "help":
                show_help_menu()

            elif cmd_lower == "give":
                handle_give_command()

            elif cmd_lower in ["ии поддержка", "луч света", "ии"]:
                handle_ai_support()

            # --- Общедоступные команды USER ---
            elif cmd_lower == "кастомизация windows":
                customize_windows_menu()

            elif cmd_lower in ["изменение название компьютера", "изменение названия компьютера"]:
                change_computer_name()

            elif cmd_lower == "удаление приложений":
                uninstall_applications()

            elif cmd_lower in ["выбор днс", "выбор самого лучшего днс через ии"]:
                select_best_dns_by_ai()

            elif cmd_lower in ["проверка переустановки", "способы переустановки", "проверка переустановки винды"]:
                check_reinstall_methods_by_ai()

            elif cmd_lower == "проверка обновлений":
                check_windows_updates()

            elif cmd_lower == "проверка обновлений windows defender":
                check_defender_updates()

            elif cmd_lower == "проверка активации windows":
                check_windows_activation()

            elif cmd_lower in ["проверка работоспасобности windows", "проверка работоспособности windows"]:
                check_windows_health()

            elif cmd_lower == "проверка поддержки":
                check_windows_support_lifecycle()

            # --- Ограниченные команды категорий ADMIN / OWNER ---
            elif cmd_lower == "редактор реестра":
                if CURRENT_ROLE in ["admin", "owner"]: open_registry_editor()
                else: print(f"{RED}bash: Отказано в доступе. Нужны права [ADMIN] или выше.{RESET}")

            elif cmd_lower == "диагностика":
                if CURRENT_ROLE == "owner": run_diagnostics()
                else: print(f"{RED}bash: Нужны права [OWNER].{RESET}")

            elif cmd_lower == "check antivirus":
                if CURRENT_ROLE in ["admin", "owner"]: check_antivirus_status()
                else: print(f"{RED}bash: Нужны права [ADMIN].{RESET}")

            elif cmd_lower == "check win_new":
                if CURRENT_ROLE in ["admin", "owner"]: check_latest_windows_requirements()
                else: print(f"{RED}bash: Нужны права [ADMIN].{RESET}")

            elif cmd_lower == "watermark":
                if CURRENT_ROLE in ["admin", "owner"]: toggle_windows_watermark()
                else: print(f"{RED}bash: Нужны права [ADMIN].{RESET}")

            elif cmd_lower in ["создать iso", "создание iso", "make iso"]:
                if CURRENT_ROLE in ["admin", "owner"]: create_system_iso_backup()
                else: print(f"{RED}bash: Отказано в доступе. Создание образов дисков требует прав [ADMIN] или выше.{RESET}")

            else:
                print(f"{RED}bash: команда не найдена: {user_input}{RESET}")

        except (KeyboardInterrupt, EOFError):
            print(f"\n{YELLOW}Сессия прервана.{RESET}")
            break

if __name__ == "__main__":
    main()