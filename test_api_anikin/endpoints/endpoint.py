import allure


class Endpoint:
    url = "http://objapi.course.qa-practice.com/object"
    response = None
    json = None
    headers = {"Content-type": "application/json"}

    @allure.step("Проверить, что код ответа равен 200")
    def check_that_status_is_200(self):
        assert self.response.status_code == 200, "Status code is incorrect"

    @allure.step("Проверить, что имя созданного поста совпадает с отправленным")
    def check_response_name_is_correct(self, expected_name):
        assert self.json["name"] == expected_name
