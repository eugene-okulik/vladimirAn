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
    print("\nStart testing")
    yield
    print("\nTesting completed")


@pytest.fixture(scope="function", autouse=True)
def before_test():
    print("\nbefore test")
    yield
    print("\nafter test")


@pytest.mark.critical
@pytest.mark.parametrize(
    "body",
    [
        {"name": "Test_shlack_1", "data": {"body": "Kamod", "userId": 1}},
        {"name": "Test_shlack_2", "data": {"body": "Divan", "userId": 2}},
        {"name": "Test_shlack_3", "data": {"body": "Stol", "userId": 3}},
    ],
)
def test_method_post(body):
    response = requests.post("http://objapi.course.qa-practice.com/object", json=body)
    assert response.status_code == 200, "Status code is incorrect"
    assert response.json()["name"] == body["name"]
    created_id = response.json()["id"]
    requests.delete(f"http://objapi.course.qa-practice.com/object/{created_id}")


@pytest.mark.medium
def test_get_object_by_id(new_post_id):
    response = requests.get(
        f"http://objapi.course.qa-practice.com/object/{new_post_id}"
    )
    assert response.status_code == 200
    assert response.json()["id"] == new_post_id


def test_method_put(new_post_id):
    body = {"name": "Test_block", "data": {"body": "Shkaf", "userId": 1}}
    response = requests.put(
        f"http://objapi.course.qa-practice.com/object/{new_post_id}", json=body
    ).json()
    assert response["name"] == "Test_block"


def test_method_patch(new_post_id):
    body = {"name": "Test_stroika"}
    response = requests.patch(
        f"http://objapi.course.qa-practice.com/object/{new_post_id}", json=body
    ).json()
    assert response["name"] == "Test_stroika"


def test_method_delete(new_post_id):
    response = requests.delete(
        f"http://objapi.course.qa-practice.com/object/{new_post_id}"
    )
    assert response.status_code == 200
