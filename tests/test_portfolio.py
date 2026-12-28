import pytest

from app import PROJECTS, SKILL_ICONS, SKILLS, create_app


@pytest.fixture
def application():
    app = create_app()
    app.config.update(TESTING=True)
    return app


@pytest.fixture
def client(application):
    return application.test_client()


def test_home_shows_profile_and_project(client):
    response = client.get("/")
    assert response.status_code == 200
    page = response.get_data(as_text=True)
    assert "Kunal Narayan Bawane" in page
    assert PROJECTS[0]["name"].strip() in page
    assert "Parul University" in page


@pytest.mark.parametrize("section", ["about", "skills", "projects", "education", "contact"])
def test_navigation_targets_exist(client, section):
    page = client.get("/").get_data(as_text=True)
    assert f'href="#{section}"' in page
    assert f'id="{section}"' in page


@pytest.mark.parametrize("path", ["/static/css/style.css", "/static/js/main.js", "/static/profile-photo.jpg"])
def test_static_assets_are_available(client, path):
    response = client.get(path)
    assert response.status_code == 200
    response.close()


def test_skill_badges_have_available_icons(client):
    page = client.get("/").get_data(as_text=True)
    for _, skills in SKILLS:
        for skill in skills:
            assert skill in SKILL_ICONS
            url = f"https://api.iconify.design/{SKILL_ICONS[skill]}.svg"
            assert url in page


def test_project_badges_have_available_icons(client):
    page = client.get("/").get_data(as_text=True)
    for project in PROJECTS:
        for technology in project["stack"]:
            assert technology in SKILL_ICONS
            url = f"https://api.iconify.design/{SKILL_ICONS[technology]}.svg"
            assert url in page


def test_resume_link_appears_only_when_file_exists(application, tmp_path):
    application.static_folder = str(tmp_path)
    client = application.test_client()
    assert "Resume ↗" not in client.get("/").get_data(as_text=True)
    (tmp_path / "files").mkdir()
    (tmp_path / "files" / "resume.pdf").touch()
    assert "Resume ↗" in client.get("/").get_data(as_text=True)
