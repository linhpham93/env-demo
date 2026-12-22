import os
from pathlib import Path

import pytest
from dotenv import load_dotenv


@pytest.fixture(scope="session")
def env_config():
    app_env = os.getenv("APP_ENV")
    assert app_env is not None, "APP_ENV is not set"

    env_file = Path(__file__).parent / f".env.{app_env}"
    load_dotenv(dotenv_path=env_file)

    base_url = os.getenv("BASE_URL")
    username = os.getenv("TEST_USER")
    password = os.getenv("TEST_PASSWORD")
    assert base_url, f"BASE_URL is empty, check the file .env.{app_env}"
    assert username, f"TEST_USER is empty, check the file .env.{app_env}"
    assert password, f"TEST_PASSWORD is empty, check the file .env.{app_env}"

    return {
        "env": app_env,
        "base_url": base_url,
        "username": username,
        "password": password,
    }