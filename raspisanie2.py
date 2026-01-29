def show_schedule():
    """Функция для отображения расписания дня"""
    
    schedule = {
        1: {
            "title": "Утро",
            "tasks": ["Проснуться", "Почистить зубы", "Зарядка", "Завтрак"]
        },
        2: {
            "title": "Полдень", 
            "tasks": ["Уборка", "Стирка"]
        },
        3: {
            "title": "День",
            "tasks": ["Досуг", "Прогулка", "Обед"]
        },
        4: {
            "title": "Вечер",
            "tasks": ["Подготовка ко сну", "Душ", "Просмотр сериала/фильма"]
        },
        5: {
            "title": "Ночь",
            "tasks": ["Сон"]
        }
    }
    
    print("=" * 40)
    print("РАСПИСАНИЕ ДНЯ".center(40))
    print("=" * 40)
    
    while True:
        print("\nВыберите пункт расписания:")
        print("-" * 40)
        
        # Вывод всех пунктов меню
        for key, value in schedule.items():
            print(f"{key}. {value['title']}")
        
        print("0. Выход")
        print("-" * 40)
        
        try:
            choice = int(input("Ваш выбор (0-5): "))
            
            if choice == 0:
                print("\nДо свидания! Хорошего дня!")
                break
            elif choice in schedule:
                selected = schedule[choice]
                print("\n" + "=" * 40)
                print(f"{selected['title'].upper()}".center(40))
                print("=" * 40)
                print("Задачи:")
                
                for i, task in enumerate(selected['tasks'], 1):
                    print(f"  {i}. {task}")
                    
                # Дополнительная информация в зависимости от времени суток
                if choice == 1:
                    print("\nРекомендация: Начните день с позитивным настроем!")
                elif choice == 2:
                    print("\nРекомендация: Включите музыку, чтобы уборка была веселее!")
                elif choice == 3:
                    print("\nРекомендация: Не забывайте пить воду в течение дня!")
                elif choice == 4:
                    print("\nРекомендация: Избегайте яркого света перед сном!")
                elif choice == 5:
                    print("\nРекомендация: Спите 7-8 часов для хорошего самочувствия!")
                    
                print("=" * 40)
                
                input("\nНажмите Enter, чтобы продолжить...")
            else:
                print("\nОшибка: Выберите число от 0 до 5!")
                
        except ValueError:
            print("\nОшибка: Введите число!")

# Запуск программы
if __name__ == "__main__":
    show_schedule()