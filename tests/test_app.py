import email

from app import app, init_db

init_db()


def test_homepage():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200


def test_intake_page():
    client = app.test_client()
    response = client.get("/intake")
    assert response.status_code == 200


def test_dashboard_is_disabled():
    client = app.test_client()
    response = client.get("/dashboard")
    assert response.status_code == 403


def test_patient_details_are_disabled():
    client = app.test_client()
    response = client.get("/patient/1")
    assert response.status_code == 403

def test_status_update_is_disabled():
    app.config["WTF_CSRF_ENABLED"] = False
    try:
        response = app.test_client().post("/update_status/1", data={"status": "Complete"})
    finally:
        app.config["WTF_CSRF_ENABLED"] = True
    assert response.status_code == 403


def test_email_text_is_escaped_and_name_stays_out_of_url(monkeypatch, tmp_path):
    sent = []

    class FakeSMTP:
        def __init__(self, *args): pass
        def __enter__(self): return self
        def __exit__(self, *args): return False
        def starttls(self): pass
        def login(self, *args): pass
        def sendmail(self, sender, to, message): sent.append(message)

    monkeypatch.setattr("app.smtplib.SMTP", FakeSMTP)
    monkeypatch.setattr("app.DATABASE", str(tmp_path / "test.db"))
    monkeypatch.setitem(app.config, "WTF_CSRF_ENABLED", False)
    init_db()

    response = app.test_client().post("/intake", data={
        "clinic_name": "medi-family", "full_name": "Test Person",
        "email": "test@example.com", "phone": "07000000000",
        "concern": "<a href=x>click</a>", "urgency": "Low"})

    assert response.status_code == 302
    assert "Test" not in response.headers["Location"]
    body = email.message_from_string(sent[0]).get_payload()[0].get_payload(decode=True).decode()
    assert "&lt;a href=x&gt;" in body
    assert "<a href=x>" not in body