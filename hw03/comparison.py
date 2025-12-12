import timeit
from kmp_algorithm import kmp_search
from boyer_moore_algorithm import boyer_moore_search
from rabin_karp_algorithm import rabin_karp_search


def load_articles():
    """Завантажує текстові файли"""
    articles = {}
    
    try:
        with open('article1.txt', 'r', encoding='utf-8') as f:
            articles['article1'] = f.read()
        print(f"✓ Стаття 1 завантажена ({len(articles['article1'])} символів)")
    except FileNotFoundError:
        print("✗ Файл article1.txt не знайдено!")
        return None
    
    try:
        with open('article2.txt', 'r', encoding='utf-8') as f:
            articles['article2'] = f.read()
        print(f"✓ Стаття 2 завантажена ({len(articles['article2'])} символів)")
    except FileNotFoundError:
        print("✗ Файл article2.txt не знайдено!")
        return None
    
    return articles


def test_algorithm(algo_func, text, pattern, iterations=100):
    """Тестує один алгоритм і повертає час виконання"""
    try:
        time_taken = timeit.timeit(
            lambda: algo_func(text, pattern),
            number=iterations
        )
        return (time_taken / iterations) * 1000000
    except Exception as e:
        print(f"Помилка: {e}")
        return None


def run_tests(articles):
    """Запускає всі тести"""
    patterns = ['алгоритм', 'пошук', 'структура']
    
    for article_name, text in articles.items():
        print(f"\n{'='*70}")
        print(f"Тестування {article_name} ({len(text)} символів)")
        print(f"{'='*70}")
        
        for pattern in patterns:
            print(f"\nПошук: '{pattern}'")
            print(f"{'-'*70}")
            print(f"{'Алгоритм':<18} {'Час (мкс)':<15}")
            print(f"{'-'*70}")
            
            # Тестуємо кожен алгоритм
            kmp_time = test_algorithm(kmp_search, text, pattern)
            bm_time = test_algorithm(boyer_moore_search, text, pattern)
            rk_time = test_algorithm(rabin_karp_search, text, pattern)
            
            algo_results = {
                'KMP': kmp_time,
                'Boyer-Moore': bm_time,
                'Rabin-Karp': rk_time
            }
            
            # Виводимо результати
            for algo_name, time_us in algo_results.items():
                if time_us:
                    print(f"{algo_name:<18} {time_us:<15.4f}")
            
            # Визначаємо найшвидший алгоритм
            times = {name: t for name, t in algo_results.items() if t}
            fastest = min(times, key=times.get)
            slowest = max(times, key=times.get)
            speedup = times[slowest] / times[fastest]
            
            print(f"\n⚡ Найшвидший: {fastest} ({times[fastest]:.4f} мкс)")
            print(f"🐌 Найповільніший: {slowest} ({times[slowest]:.4f} мкс)")
            print(f"📊 Прискорення: {speedup:.2f}x\n")


def main():
    print("\n" + "="*70)
    print("ТЕСТУВАННЯ АЛГОРИТМІВ ПОШУКУ ПІДРЯДКА")
    print("="*70)
    
    # Завантажуємо статті
    print("\n📂 Завантаження текстів...")
    articles = load_articles()
    
    if not articles:
        print("✗ Помилка при завантаженні файлів!")
        return
    
    # Запускаємо тесты
    print("\n📊 Запуск тестів...")
    run_tests(articles)


if __name__ == "__main__":
    main()
