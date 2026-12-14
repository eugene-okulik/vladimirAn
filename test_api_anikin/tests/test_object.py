import pytest
import allure


@pytest.mark.critical
@pytest.mark.parametrize(
    "body",
    [
        {"name": "Test_shlack_1", "data": {"body": "Kamod", "userId": 1}},
        {"name": "Test_shlack_2", "data": {"body": "Divan", "userId": 2}},
        {"name": "Test_shlack_3", "data": {"body": "Stol", "userId": 3}},
    ],
)
@allure.feature("Posts")
@allure.story("Create posts")
@allure.title("Создание поста с данными: {body}")
def test_method_post(create_object_endpoint, delete_object_endpoint, body):
    create_object_endpoint.create_new_object(payload=body)
    create_object_endpoint.check_that_status_is_200()
    create_object_endpoint.check_response_name_is_correct(body["name"])
    delete_object_endpoint.delete_object_by_id(create_object_endpoint.object_id)


@allure.feature("Posts")
@allure.story("Get posts")
@allure.title("Получение поста по его ID")
@pytest.mark.medium
def test_get_object_by_id(get_object_endpoint, new_post_id):
    get_object_endpoint.get_object_by_id(new_post_id)
    get_object_endpoint.check_that_status_is_200()
    get_object_endpoint.check_response_id_is_correct(new_post_id)


@allure.feature("Posts")
@allure.story("Manipulate posts")
@allure.title("Изменение поста по его ID")
def test_method_put(update_object_endpoint, new_post_id):
    body = {"name": "Test_block", "data": {"body": "Shkaf", "userId": 1}}
    update_object_endpoint.put_object(new_post_id, payload=body)
    update_object_endpoint.check_that_status_is_200()
    update_object_endpoint.check_response_name_is_correct(body["name"])


@allure.feature("Posts")
@allure.story("Manipulate posts")
@allure.title("Изменение поста по его ID через patch")
def test_method_patch(update_object_endpoint, new_post_id):
    body = {"name": "Test_stroika"}
    update_object_endpoint.patch_object(new_post_id, payload=body)
    update_object_endpoint.check_that_status_is_200()
    update_object_endpoint.check_response_name_is_correct(body["name"])


@allure.feature("Posts")
@allure.story("Manipulate posts")
@allure.title("Удаление поста по его ID")
def test_method_delete(delete_object_endpoint, new_post_id):
    delete_object_endpoint.delete_object_by_id(new_post_id)
    delete_object_endpoint.check_that_status_is_200()
