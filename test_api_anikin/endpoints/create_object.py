import requests
import allure
from endpoints.endpoint import Endpoint


class CreateObject(Endpoint):
    object_id = None

    @allure.step("Отправить POST-запрос для создания нового поста")
    def create_new_object(self, payload, headers=None):
        headers = headers if headers else self.headers
        self.response = requests.post(self.url, json=payload, headers=headers)
        self.json = self.response.json()
        if self.response.status_code == 200:
            self.object_id = self.json.get("id")
        return self.response
