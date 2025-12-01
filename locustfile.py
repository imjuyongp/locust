from locust import HttpUser, task, between, TaskSet


class UserBehavior(TaskSet):
    @task
    def get_user_detail(self):
        user_id = 1
        self.client.get(f'/user/{user_id}')

    @task
    def home(self):
        self.client.get('/')


class LocustUser(HttpUser):
    host = "<https://locust.load-test.com>"
    tasks = [UserBehavior]
    wait_time = between(1, 4)