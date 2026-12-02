import requests


def metod_post():
    body = {"title": "Test_shlack", "body": "Kamod", "userId": 1}
    headers = {"Content-Type": "application/json"}
    response = requests.post(
        "http://objapi.course.qa-practice.com/posts", json=body, headers=headers
    )

    assert response.status_code == 201, "Status code is incorrect"
    assert response.json()["id"] == 101, "Id is incorrect"


metod_post()


def new_post():
    body = {"title": "Test_shlack", "body": "Kamod", "userId": 1}
    headers = {"Content-Type": "application/json"}
    response = requests.post(
        "http://objapi.course.qa-practice.com/posts", json=body, headers=headers
    )
    return response.json()["id"]


def clear(post_id):
    requests.delete(f"http://objapi.course.qa-practice.com/posts/{post_id}")


def metod_put():
    post_id = new_post()
    body = {"title": "Test_block", "body": "Shkaf", "userId": 1}
    headers = {"Content-Type": "application/json"}
    response = requests.put(
        f"http://objapi.course.qa-practice.com/posts/{post_id}",
        json=body,
        headers=headers,
    ).json()

    assert response["title"] == "Test_block"
    clear(post_id)


def metod_patch():
    post_id = new_post()
    body = {"title": "Test_stroika", "userId": 7}
    headers = {"Content-Type": "application/json"}
    response = requests.patch(
        f"http://objapi.course.qa-practice.com/posts/{post_id}",
        json=body,
        headers=headers,
    ).json()
    print(response)
    clear(post_id)


metod_patch()


def metod_delete():
    post_id = new_post()
    response = requests.delete(f"http://objapi.course.qa-practice.com/posts/{post_id}")
    print(response.json())


metod_delete()

# Сделал согласно видео, но тестовая среда не сохраняет больше 100,
# только имитирует но в БД не сохраняет, поэтому возвращает пустой массив
