import requests


def metod_post():

    body = {"name": "Test_shlack", "data": {"body": "Kamod", "userId": 1}}
    response = requests.post("http://objapi.course.qa-practice.com/object", json=body)

    assert response.status_code in [200, 201], "Status code is incorrect"


metod_post()


def new_post():
    body = {"name": "Test_shlack", "data": {"body": "Kamod", "userId": 1}}
    response = requests.post("http://objapi.course.qa-practice.com/object", json=body)
    return response.json()["id"]


def clear(post_id):
    requests.delete(f"http://objapi.course.qa-practice.com/object/{post_id}")


def metod_put():
    post_id = new_post()
    body = {"name": "Test_block", "data": {"body": "Shkaf", "userId": 1}}
    response = requests.put(
        f"http://objapi.course.qa-practice.com/object/{post_id}", json=body
    ).json()
    assert response["name"] == "Test_block"
    clear(post_id)


def metod_patch():
    post_id = new_post()
    body = {"name": "Test_stroika"}
    response = requests.patch(
        f"http://objapi.course.qa-practice.com/object/{post_id}", json=body
    ).json()
    assert response["name"] == "Test_stroika"
    clear(post_id)


metod_patch()


def metod_delete():
    post_id = new_post()
    response = requests.delete(f"http://objapi.course.qa-practice.com/object/{post_id}")
    assert response.status_code == 200


metod_delete()
