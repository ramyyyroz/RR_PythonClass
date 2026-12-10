
import mysql.connector
import yaml
import os


class DatabaseConnection:

    def __init__(self):
        config_path = os.path.join(
            os.path.dirname(__file__),
            "database.yaml"
        )

        with open(config_path, "r") as file:
            self.config = yaml.safe_load(file)

    def connect(self):
        return mysql.connector.connect(
            host=self.config["host"],
            port=self.config["port"],
            user=self.config["user"],
            password=self.config["password"],
            database=self.config["database"]
        )
