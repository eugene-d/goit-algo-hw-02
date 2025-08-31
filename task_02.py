# Завдання 2 - перевірка паліндромів через deque

from collections import deque


def is_palindrome(input_string: str) -> bool:
    if not input_string:
        return True  # Empty string is considered a palindrome
    
    # створюємо deque і додаємо тільки літери в нижньому регістрі
    character_deque = deque()
    
    for char in input_string.lower():
        if char.isalpha():
            character_deque.append(char)
    
    # порівнюємо символи з обох кінців
    while len(character_deque) > 1:
        left_character = character_deque.popleft()
        right_character = character_deque.pop()
        
        if left_character != right_character:
            return False
    
    return True


def normalize_string(input_string: str) -> str:
    # нормалізує рядок - прибирає пробіли і пунктуацію
    return ''.join(char.lower() for char in input_string if char.isalpha())


def palindrome_check(input_string: str) -> dict:
    # детальний аналіз паліндрому покроково
    original_string = input_string
    normalized_string = normalize_string(input_string)
    
    if not normalized_string:
        return {
            'original': original_string,
            'normalized': normalized_string,
            'is_palindrome': True,
            'message': 'Empty string (after normalization) is considered a palindrome'
        }
    
    character_deque = deque(normalized_string)
    comparisons = []
    
    original_deque = deque(normalized_string)
    
    while len(character_deque) > 1:
        left_char = character_deque.popleft()
        right_char = character_deque.pop()
        
        comparison_result = left_char == right_char
        comparisons.append({
            'left': left_char,
            'right': right_char,
            'match': comparison_result
        })
        
        if not comparison_result:
            break
    
    is_palindrome_result = all(comp['match'] for comp in comparisons)
    
    return {
        'original': original_string,
        'normalized': normalized_string,
        'is_palindrome': is_palindrome_result,
        'comparisons': comparisons,
        'deque_contents': list(original_deque),
        'message': f"{'Palindrome detected' if is_palindrome_result else 'Not a palindrome'}"
    }


def demo():
    # демонстрація роботи функцій
    print("Демонстрація перевірки паліндромів\n")
    
    test_cases = [
        # прості паліндроми
        "racecar",
        "level", 
        "radar",
        
        # фрази з пробілами
        "A man a plan a canal Panama",
        "race a car",
        "Was it a rat I saw",
        
        # різний регістр
        "Madam",
        "Step on no pets", 
        "Mr. Owl ate my metal worm",
        
        # не паліндроми
        "hello",
        "python",
        "algorithm",
        
        # крайні випадки
        "",
        "a",
        "ab",
        "aba"
    ]
    
    print("Базова перевірка паліндромів:")
    print("-" * 50)
    
    for test_string in test_cases:
        result = is_palindrome(test_string)
        normalized = normalize_string(test_string)
        
        status = "YES" if result else "NO"
        print(f"{status} '{test_string}' -> '{normalized}' -> {result}")
    
    print("\n" + "-" * 50)
    print("Аналіз обраних прикладів:")
    print("-" * 50)
    
    examples = [
        "A man a plan a canal Panama",
        "race a car", 
        "hello world"
    ]
    
    for example in examples:
        print(f"\nАналіз: '{example}'")
        analysis = palindrome_check(example)
        
        print(f"  Нормалізований: '{analysis['normalized']}'")
        print(f"  Вміст deque: {analysis['deque_contents']}")
        print(f"  Результат: {analysis['message']}")
        
        if 'comparisons' in analysis and analysis['comparisons']:
            print("  Посимвольно:")
            for i, comp in enumerate(analysis['comparisons'], 1):
                match_symbol = "OK" if comp['match'] else "FAIL" 
                print(f"    {i}. '{comp['left']}' vs '{comp['right']}' {match_symbol}")


def interactive_palindrome_test():
    # інтерактивний тест для користувача
    print("\n" + "-"*50)
    print("Інтерактивне тестування паліндромів")
    print("-"*50)
    print("Введіть рядки для перевірки (порожній рядок для завершення):")
    
    while True:
        user_input = input("\nВведіть рядок: ").strip()
        
        if not user_input:
            print("Тестування завершено!")
            break
        
        result = is_palindrome(user_input)
        analysis = palindrome_check(user_input)
        
        print(f"\nРезультат для '{user_input}':")
        print(f"  Нормалізовано: '{analysis['normalized']}'")
        print(f"  Паліндром: {'Так' if result else 'Ні'}")
        print(f"  {analysis['message']}")


if __name__ == "__main__":
    demo()
    
    # інтерактивний тест
    # interactive_palindrome_test()