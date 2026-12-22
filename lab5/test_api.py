from lab4.app import create_app


def test_empty_task_list(tmp_path):
    app = create_app(tmp_path / 'tasks.db', tmp_path / 'tasks.json')
    with app.test_client() as client:
        response = client.get('/tasks')
    assert response.status_code == 200
    assert response.get_json() == []
