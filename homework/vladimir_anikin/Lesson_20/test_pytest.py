import requests
import pytest


@pytest.fixture()
def new_post_id():
    body = {"name": "Test_shlack", "data": {"body": "Kamod", "userId": 1}}
    headers = {"Content-Type": "application/json"}
    response = requests.post(
        "http://objapi.course.qa-practice.com/object", json=body, headers=headers
    )
    post_id = response.json()["id"]
    yield post_id
    requests.delete(f"http://objapi.course.qa-practice.com/object/{post_id}")


@pytest.fixture(scope="session", autouse=True)
def start_testing():
    print("Start testing")
    yield
    print("Testing completed")


@pytest.fixture(scope="function", autouse=True)
def before_test():
    print("before test")
    yield
    print("after test")


@pytest.mark.parametrize(
    "body",
    [
        {"name": "Test_shlack_1", "data": {"body": "Kamod", "userId": 1}},
        {"name": "Test_shlack_2", "data": {"body": "Divan", "userId": 2}},
        {"name": "Test_shlack_3", "data": {"body": "Stol", "userId": 3}},
    ],
)
@pytest.mark.critical
def test_metod_post(body):

    response = requests.post("http://objapi.course.qa-practice.com/object", json=body)
    assert response.status_code in [200, 201], "Status code is incorrect"
    created_id = response.json()["id"]
    requests.delete(f"http://objapi.course.qa-practice.com/object/{created_id}")


@pytest.mark.medium
def test_metod_put(new_post_id):
    body = {"name": "Test_block", "data": {"body": "Shkaf", "userId": 1}}
    response = requests.put(
        f"http://objapi.course.qa-practice.com/object/{new_post_id}", json=body
    ).json()
    assert response["name"] == "Test_block"


def test_metod_patch(new_post_id):
    body = {"name": "Test_stroika"}
    response = requests.patch(
        f"http://objapi.course.qa-practice.com/object/{new_post_id}", json=body
    ).json()
    assert response["name"] == "Test_stroika"


def test_metod_delete(new_post_id):
    response = requests.delete(
        f"http://objapi.course.qa-practice.com/object/{new_post_id}"
    )
    assert response.status_code == 200
