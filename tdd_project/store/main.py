from fastapi import FastAPI
from core.config import settings


class App:
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs, version='0.0.1')
        title = settings.PROJECT_NAME
        roth_path = settings.ROOT_PATH

app = App()
