# Завдання 1 - система обробки заявок з чергою
# реалізує симуляцію сервісного центру
# використовує FIFO черга для заявок

import queue
from typing import Dict, Optional


class RequestProcessor:
    # основний клас для обробки заявок
    
    def __init__(self):
        # ініціалізуємо систему
        self.request_queue = queue.Queue()
        self.processed_requests_count = 0
        self.total_generated_requests = 0
        self.next_request_id = 1000
    
    def generate_unique_request_id(self) -> str:
        # генерує унікальний ID для заявки
        request_id = f"REQ-{self.next_request_id}"
        self.next_request_id += 1
        return request_id
    
    def generate_request(self) -> str:
        # створює нову заявку і додає до черги
        request_id = self.generate_unique_request_id()
        
        # додаємо заявку в чергу
        self.request_queue.put(request_id)
        self.total_generated_requests += 1
        
        print(f"Нова заявка створена: {request_id}")
        return request_id
    
    def process_request(self) -> Optional[str]:
        # обробляем заявку з черги (FIFO порядок)
        try:
            # беремо заявку з черги без блокування
            current_request_id = self.request_queue.get_nowait()
            
            self.processed_requests_count += 1
            
            print(f"Заявка {current_request_id} успішно оброблена!")
            
            # відмічаємо завдання як виконане
            self.request_queue.task_done()
            
            return current_request_id
            
        except queue.Empty:
            print("Черга заявок пуста. Немає заявок для обробки.")
            return None
    
    
    def get_queue_status(self) -> Dict[str, int]:
        # повертає статистику черги
        return {
            'pending_requests': self.request_queue.qsize(),
            'processed_requests': self.processed_requests_count,
            'total_generated': self.total_generated_requests
        }
    
    def display_queue_status(self) -> None:
        # показує статус черги
        status = self.get_queue_status()
        print(f"\nСтатус черги:")
        print(f"   Заявок у черзі: {status['pending_requests']}")
        print(f"   Оброблено заявок: {status['processed_requests']}")
        print(f"   Всього створено: {status['total_generated']}")
        print(f"   Ефективність: {status['processed_requests']}/{status['total_generated']}")


def demo():
    # демонстрація роботи системи черг
    processor = RequestProcessor()
    
    print("Демонстрація системи обробки заявок\n")
    
    print("1. Генерація кількох заявок:")
    for i in range(5):
        processor.generate_request()
    
    processor.display_queue_status()
    
    # обробляємо декілька заявок
    print("\n2. Обробка заявок з черги:")
    for _ in range(3):
        processor.process_request()
    
    processor.display_queue_status()
    
    print("\n3. Генерація додаткових заявок:")
    for _ in range(2):
        processor.generate_request()
    
    processor.display_queue_status()
    
    print("\n4. Обробка всіх залишкових заявок:")
    while processor.request_queue.qsize() > 0:
        processor.process_request()
    
    processor.display_queue_status()
    
    print("\n5. Спроба обробки з пустої черги:")
    processor.process_request()


if __name__ == "__main__":
    demo()