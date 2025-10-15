import aiohttp
from typing import List

async def get_matrix(url:str) -> List[int]:
    async with (aiohttp.ClientSession() as session):
        try:
            async with session.get(url) as response:
                if response.status == 200:
                    text = await response.text()
                    matrix = parse_matrix(text)
                    return spiral_matrix(matrix)
                else:
                    raise Exception(f"HTTP Error: {response.status}")

        except aiohttp.ClientError as e:
            raise Exception(f"Network error: {e}")



def parse_matrix(text: str) -> List[List[int]]:
    all_numbers = []
    for word in text.split():
        if word.isnumeric():
            all_numbers.append(int(word))

    total_numbers = len(all_numbers)
    n = int(total_numbers ** 0.5)
    if total_numbers == n * n:
        result_matrix = []
        for i in range(0, total_numbers, n):
            result_matrix.append(all_numbers[i:i + n])
        return result_matrix
    else:
        raise ValueError("Matrix is not square")


def spiral_matrix(int_matrix: List[List[int]]) -> List[int]:
    list_result = []
    len_list = int(len(int_matrix))
    total_elements = len_list * len_list

    n = 0
    x = (len_list - 1)

    while len(list_result) != total_elements:

        if n == x:
            list_result.append(int_matrix[n][n])
            break

        for i in range(n, x):
            list_result.append(int_matrix[i][n])

        for i in range(n,x):
            list_result.append(int_matrix[x][i])

        for i in range(x,n,-1):
            list_result.append(int_matrix[i][x])

        for i in range(x,n,-1):
            list_result.append(int_matrix[n][i])

        x -= 1
        n += 1
    return list_result