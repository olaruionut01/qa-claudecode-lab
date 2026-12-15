from pathlib import Path

from taskflow.config import Settings


def test_env_file_path_is_absolute_and_points_to_app_env() -> None:
    env_file = Path(Settings.model_config["env_file"])

    assert env_file.is_absolute()
    assert env_file == Path(__file__).resolve().parents[1] / ".env"


def test_default_database_path_is_absolute_and_inside_app() -> None:
    database_url = Settings(_env_file=None).DATABASE_URL
    expected_db = (Path(__file__).resolve().parents[1] / "taskflow.db").as_posix()

    assert database_url == f"sqlite:///{expected_db}"