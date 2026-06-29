from app import app

def test_hello():
    client = app.test_client()
    response = client.get('/hello?name=Vicente')
    assert response.status_code == 200
    assert b'Vicente' in response.data
