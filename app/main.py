from fastapi import FastAPI
from datetime import date

# Создаем экземпляр приложения FastAPI
app = FastAPI(title="New Year Counter API")


# Определяем обработчик для GET запросов по пути /info
@app.get("/info")
async def get_days_until_new_year():
    """
    Возвращает количество дней до наступления нового года
    """
    # Получаем сегодняшнюю дату
    today = date.today()

    # Определяем следующий год (текущий год + 1)
    next_year = today.year + 1

    # Создаем дату следующего нового года (1 января следующего года)
    new_year_date = date(next_year, 1, 1)

    # Вычисляем разницу в днях
    days_until_new_year = (new_year_date - today).days

    # Возвращаем JSON с результатом
    return {
        "days_before_new_year": days_until_new_year
    }


# Дополнительный маршрут для проверки работы сервера
@app.get("/")
async def root():
    """
    Корневой маршрут для проверки, что сервер работает
    """
    return {
        "message": "Сервер работает! Используйте /info для получения дней до Нового года",
        "status": "active"
    }