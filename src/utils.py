import time 
import random
from functools import wraps
from selenium.common.exceptions import TimeoutException


def random_delay(min_seconds=2, max_seconds=5):
    delay = random.uniform(min_seconds, max_seconds)
    time.sleep(delay)


def retry(max_attempts=3, min_delay=3, max_delay=7):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None

            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)

                except (TimeoutException, Exception) as e:
                    last_exception = e
                    print(f"🔄️ Tentativa {attempt}/{max_attempts} falhou: {e}")

                    if attempt < max_attempts:
                        delay = random.uniform(min_delay, max_delay)
                        print(f"⏳ Aguardando {delay:.1f}s antes da próxima tentaiva...")
                        time.sleep(delay)

            raise last_exception
        return wrapper
    return decorator
