import requests
import allure
from endpoints.endpoint import Endpoint


class DeleteObject(Endpoint):
    @allure.step("Удалить пост по его ID")
    def delete_object_by_id(self, object_id, headers=None):
        headers = headers if headers else self.headers
        self.response = requests.delete(f"{self.url}/{object_id}", headers=headers)
        return self.response
