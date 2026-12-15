from locust import HttpUser, task, between


class ObjectApiUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def object_lifecycle(self):
        headers = {"Content-Type": "application/json"}

        payload = {"name": "Test object", "data": {"color": "blue", "size": "large"}}
        response = self.client.post("/object", json=payload, headers=headers)

        if response.status_code == 200:
            obj_id = response.json().get("id")

            self.client.get(f"/object/{obj_id}", name="/object/[id]")

            put_payload = {
                "name": "Updated object",
                "data": {"color": "red", "size": "medium"},
            }
            self.client.put(
                f"/object/{obj_id}",
                json=put_payload,
                headers=headers,
                name="/object/[id]",
            )

            patch_payload = {"name": "Patched object"}
            self.client.patch(
                f"/object/{obj_id}",
                json=patch_payload,
                headers=headers,
                name="/object/[id]",
            )

            self.client.delete(f"/object/{obj_id}", name="/object/[id]")
