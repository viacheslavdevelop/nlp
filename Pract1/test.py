import requests


def search_vacancies(query, area=1, per_page=5):
    """Ищет вакансии на hh.ru по ключевому слову.

    :param query: Ключевое слово для поиска (например, 'Python')
    :param area: ID региона (1 — Москва, 2 — Санкт-Петербург)
    :param per_page: Количество вакансий на страницу (макс. 100)
    """
    url = "https://hh.ru/search/vacancy"

    # Обязательно указываем User-Agent с контактами, чтобы API не блокировал запросы
    headers = {
        "User-Agent": "MyHHParserApp/1.0 (my-email@example.com)"  # Замените на свою почту
    }

    params = {"text": query, "area": area, "per_page": per_page}

    try:
        response = requests.get(url, headers=headers, params=params)

        # Проверяем успешность запроса (код 200)
        if response.status_code == 200:
            data = response.json()
            vacancies = data.get("items", [])

            print(
                f"Найдено вакансий по запросу '{query}': {data.get('found', 0)}\n"
            )
            print(f"Вывод первых {len(vacancies)} результатов:\n")

            for vacancy in vacancies:
                name = vacancy.get("name")
                employer = vacancy.get("employer", {}).get("name")
                alternate_url = vacancy.get("alternate_url")

                # Обработка зарплаты (она может быть не указана или быть в разной валюте)
                salary_data = vacancy.get("salary")
                if salary_data:
                    salary_from = salary_data.get("from")
                    salary_to = salary_data.get("to")
                    currency = salary_data.get("currency")
                    salary_str = f"{salary_from or 0} - {salary_to or '...'} {currency}"
                else:
                    salary_str = "Зарплата не указана"

                print(f"📌 {name}")
                print(f"   Компания: {employer}")
                print(f"   Зарплата: {salary_str}")
                print(f"   Ссылка: {alternate_url}")
                print("-" * 50)
        else:
            print(
                f"Ошибка выполнения запроса: {response.status_code} {response.text}"
            )

    except Exception as e:
        print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    # Ищем 5 вакансий для 'Python-разработчик' в Москве (area=1)
    search_vacancies(query="Python разработчик", area=1, per_page=5)
