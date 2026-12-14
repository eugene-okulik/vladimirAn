import requests
import allure
from endpoints.endpoint import Endpoint


class GetObject(Endpoint):
    @allure.step("Получить пост по его ID")
    def get_object_by_id(self, object_id, headers=None):
        headers = headers if headers else self.headers
        self.response = requests.get(f"{self.url}/{object_id}", headers=headers)
        self.json = self.response.json()
        return self.response

    @allure.step("Проверить, что ID полученного поста совпадает с ожидаемым")
    def check_response_id_is_correct(self, expected_id):
        assert self.json["id"] == expected_id
