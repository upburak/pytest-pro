"""Terminalsiz masaüstü modu: kalıcı şifre, çalışan sunucuyu tanıma ve panelden kapatma."""
import os
import socket
import time

import pytest
import waitress

from pytest_pro import desktop

from conftest import TEACHER


def test_teacher_key_is_created_once_and_reused(tmp_path):
    path = tmp_path / ".ogretmen-sifresi"
    key = desktop.teacher_key(str(path))
    assert key.isdigit() and len(key) == 6
    assert desktop.teacher_key(str(path)) == key  # her açılışta aynı şifre
    path.write_text("   \n", encoding="utf-8")
    assert desktop.teacher_key(str(path)).isdigit()  # boş dosya yeni şifreyle onarılır


def test_port_state_free_and_busy():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    assert desktop.port_state(port) == "free"
    with socket.socket() as s:  # Başka bir program portu tutuyor
        s.bind(("127.0.0.1", 0))
        s.listen()
        assert desktop.port_state(s.getsockname()[1]) == "busy"


def test_panel_url_carries_key_in_fragment_only():
    url = desktop.panel_url(5000, "123456")
    assert url == "http://127.0.0.1:5000/ogretmen#sifre=123456"  # parça sunucuya hiç gönderilmez


def test_shutdown_only_in_desktop_mode_and_needs_teacher(app, client):
    assert client.post("/api/kapat", headers=TEACHER).status_code == 404
    assert client.get("/api/info", headers=TEACHER).get_json()["desktop"] is False
    calls = []
    app.extensions["pytest_kapat"] = lambda: calls.append(1)
    assert client.post("/api/kapat").status_code == 401
    assert client.get("/api/info", headers=TEACHER).get_json()["desktop"] is True
    assert client.post("/api/kapat", headers=TEACHER).status_code == 200
    assert calls == [1]


def test_data_dir_is_project_folder_from_source_and_user_folder_when_packaged(tmp_path, monkeypatch):
    from pytest_pro import app as app_mod
    monkeypatch.delenv("PYTEST_VERI_KLASORU", raising=False)
    assert app_mod.data_dir() == app_mod.BASE_DIR
    monkeypatch.setattr(app_mod.sys, "frozen", True, raising=False)
    monkeypatch.setenv("APPDATA", str(tmp_path))
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    d = app_mod.data_dir()
    assert d.startswith(str(tmp_path)) and os.path.isdir(d)  # paket klasörü (geçici) kullanılmaz
    monkeypatch.setenv("PYTEST_VERI_KLASORU", str(tmp_path / "ozel"))
    assert app_mod.data_dir() == str(tmp_path / "ozel")


@pytest.mark.parametrize("asked_to_close", [True, False])
def test_socket_error_is_ignored_only_while_closing(monkeypatch, tmp_path, asked_to_close):
    """Mac'te panelden kapatınca select() "Bad file descriptor" verir; bu çökme sayılmaz, diğer hatalar gizlenmez."""
    apps = []

    class Server:
        closed = False

        def close(self):
            self.closed = True

        def run(self):
            if asked_to_close:
                apps[0].extensions["pytest_kapat"]()
                deadline = time.monotonic() + 5
                while not self.closed and time.monotonic() < deadline:
                    time.sleep(0.01)
            raise OSError(9, "Bad file descriptor")

    def create_server(app, **kw):
        apps.append(app)
        return Server()

    monkeypatch.setattr(waitress, "create_server", create_server)
    monkeypatch.setattr(desktop, "port_state", lambda port: "free")
    monkeypatch.setattr(desktop, "_open_when_ready", lambda port, key: None)
    monkeypatch.setenv("PYTEST_SIFRE", "123456")
    monkeypatch.setenv("PYTEST_DB", str(tmp_path / "t.db"))
    if asked_to_close:
        assert desktop.run() == 0
    else:
        with pytest.raises(OSError):
            desktop.run()
