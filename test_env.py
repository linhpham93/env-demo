def test_show_environment(env_config):
    print(f"ENV is {env_config['env']}")
    print(f"BASE_URL is {env_config['base_url']}")
    print(f"TEST_USER is {env_config['username']}")
    assert env_config["base_url"].startswith("https://")


def test_password_exists(env_config):
    assert len(env_config["password"]) > 0