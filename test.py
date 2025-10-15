import asyncio
from matrix import get_matrix

SOURCE_URL = 'https://raw.githubusercontent.com/avito-tech/python-trainee-assignment/main/matrix.txt'
EXPECTED = [10, 50, 90, 130,
    140, 150, 160, 120,
    80, 40, 30, 20,
    60, 100, 110, 70]

async def test_get_matrix():
    result = await get_matrix(SOURCE_URL)
    print("Результат:", result)
    print("Ожидаемый:", EXPECTED)
    print("Тест пройден:", result == EXPECTED)
    return result

if __name__ == "__main__":
    asyncio.run(test_get_matrix())