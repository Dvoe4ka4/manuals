#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
from colorama import init, Fore, Back, Style

# Инициализация colorama для цветного вывода
init(autoreset=True)

class OSINTMenu:
    def __init__(self):
        self.files = {
            '1': 'osint.txt',
            '2': 'doxxing.txt', 
            '3': 'anonymity.txt',
            '4': 'fake_mining.txt',
            '5': 'passwords.txt'
        }
        
    def clear_screen(self):
        """Очистка экрана"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_banner(self):
        """Красивый баннер"""
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.YELLOW}          OSINT TOOLKIT - SECURITY MANUALS")
        print(f"{Fore.CYAN}{'='*60}")
        print()
    
    def print_menu(self):
        """Вывод цветного меню"""
        print(f"{Fore.GREEN}╔══════════════════════════════════════════════════╗")
        print(f"{Fore.GREEN}║                {Fore.YELLOW}📁 ВЫБЕРИ МАНУАЛ {Fore.GREEN}                ║")
        print(f"{Fore.GREEN}╠══════════════════════════════════════════════════╣")
        print(f"{Fore.GREEN}║ {Fore.CYAN}[1] {Fore.WHITE}OSINT {Fore.MAGENTA}🔍 - Разведка в интернете          {Fore.GREEN}║")
        print(f"{Fore.GREEN}║ {Fore.CYAN}[2] {Fore.RED}DOXXING {Fore.MAGENTA}⚠️ - Защита от доксинга          {Fore.GREEN}║")
        print(f"{Fore.GREEN}║ {Fore.CYAN}[3] {Fore.BLUE}ANONYMOUS {Fore.MAGENTA}🎭 - Анонимность в сети        {Fore.GREEN}║")
        print(f"{Fore.GREEN}║ {Fore.CYAN}[4] {Fore.YELLOW}FAKE MINING {Fore.MAGENTA}⛏️ - Лжеминирование             {Fore.GREEN}║")
        print(f"{Fore.GREEN}║ {Fore.CYAN}[5] {Fore.GREEN}PASSWORDS {Fore.MAGENTA}🔐 - Безопасность паролей      {Fore.GREEN}║")
        print(f"{Fore.GREEN}║ {Fore.CYAN}[0] {Fore.RED}EXIT {Fore.MAGENTA}🚪 - Выход                      {Fore.GREEN}║")
        print(f"{Fore.GREEN}╚══════════════════════════════════════════════════╝")
        print()
    
    def read_file(self, filename):
        """Чтение содержимого файла"""
        try:
            if os.path.exists(filename):
                with open(filename, 'r', encoding='utf-8') as file:
                    content = file.read()
                return content
            else:
                return f"{Fore.RED}Файл {filename} не найден!\n\n{Fore.YELLOW}Создай файл {filename} с содержимым мануала."
        except Exception as e:
            return f"{Fore.RED}Ошибка при чтении файла: {str(e)}"
    
    def display_content(self, content, title):
        """Красивый вывод содержимого"""
        self.clear_screen()
        print(f"{Fore.CYAN}{'='*60}")
        print(f"{Fore.YELLOW}{title.center(60)}")
        print(f"{Fore.CYAN}{'='*60}")
        print()
        print(content)
        print()
        print(f"{Fore.CYAN}{'='*60}")
        input(f"{Fore.GREEN}Нажмите Enter для возврата в меню...")
    
    def check_files_exist(self):
        """Проверяем наличие файлов"""
        missing_files = []
        for filename in self.files.values():
            if not os.path.exists(filename):
                missing_files.append(filename)
        return missing_files
    
    def run(self):
        """Основной цикл программы"""
        # Проверяем файлы
        missing = self.check_files_exist()
        if missing:
            print(f"{Fore.RED}⚠️  Внимание! Отсутствуют файлы:")
            for file in missing:
                print(f"{Fore.YELLOW}   - {file}")
            print(f"\n{Fore.CYAN}Создай эти файлы или программа может работать некорректно.")
            input(f"{Fore.GREEN}Нажми Enter чтобы продолжить...")
        
        while True:
            self.clear_screen()
            self.print_banner()
            self.print_menu()
            
            choice = input(f"{Fore.YELLOW}Выбери вариант [{Fore.CYAN}0-5{Fore.YELLOW}]: {Fore.WHITE}")
            
            if choice == '0':
                print(f"{Fore.RED}Выход... Пока, братан! 👋")
                break
            
            elif choice in self.files:
                filename = self.files[choice]
                content = self.read_file(filename)
                
                # Определяем заголовок в зависимости от выбора
                titles = {
                    '1': '🔍 OSINT - OPEN SOURCE INTELLIGENCE',
                    '2': '⚠️  DOXXING PROTECTION - ЗАЩИТА ОТ ДОКСИНГА',
                    '3': '🎭 ANONYMITY - АНОНИМНОСТЬ В СЕТИ', 
                    '4': '⛏️  FAKE MINING - ЛЖЕМИНИРОВАНИЕ',
                    '5': '🔐 PASSWORDS - БЕЗОПАСНОСТЬ ПАРОЛЕЙ'
                }
                
                self.display_content(content, titles[choice])
            
            else:
                print(f"{Fore.RED}Неверный выбор! Попробуй снова.")
                input(f"{Fore.YELLOW}Нажми Enter чтобы продолжить...")

def check_requirements():
    """Проверка наличия необходимых библиотек"""
    try:
        import colorama
        return True
    except ImportError:
        print(f"{Fore.RED}Требуется установить colorama!")
        print(f"{Fore.YELLOW}Установи: pip install colorama")
        return False

def main():
    """Главная функция"""
    if not check_requirements():
        sys.exit(1)
    
    # Запускаем меню
    menu = OSINTMenu()
    menu.run()

if __name__ == "__main__":
    main()
