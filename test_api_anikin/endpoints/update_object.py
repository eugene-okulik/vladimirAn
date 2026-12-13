import requests
import allure
from endpoints.endpoint import Endpoint


class UpdateObject(Endpoint):
    object_id = None

    @allure.step("Изменить пост по его ID через PUT")
    def put_object(self, object_id, payload, headers=None):
        headers = headers if headers else self.headers
        self.response = requests.put(
            f"{self.url}/{object_id}", json=payload, headers=headers
        )
        self.json = self.response.json()
        return self.response

    @allure.step("Изменить пост по его ID через PATCH")
    def patch_object(self, object_id, payload, headers=None):
        headers = headers if headers else self.headers
        self.response = requests.patch(
            f"{self.url}/{object_id}", json=payload, headers=headers
        )
        self.json = self.response.json()
        return self.response
