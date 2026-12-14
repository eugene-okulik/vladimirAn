import pytest
from endpoints.create_object import CreateObject
from endpoints.get_object import GetObject
from endpoints.update_object import UpdateObject
from endpoints.delete_object import DeleteObject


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


@pytest.fixture()
def create_object_endpoint():
    return CreateObject()


@pytest.fixture()
def get_object_endpoint():
    return GetObject()


@pytest.fixture()
def update_object_endpoint():
    return UpdateObject()


@pytest.fixture()
def delete_object_endpoint():
    return DeleteObject()


@pytest.fixture()
def new_post_id(create_object_endpoint, delete_object_endpoint):
    body = {"name": "Test_shlack", "data": {"body": "Kamod", "userId": 1}}
    create_object_endpoint.create_new_object(body)
    post_id = create_object_endpoint.object_id
    yield post_id
    delete_object_endpoint.delete_object_by_id(post_id)
