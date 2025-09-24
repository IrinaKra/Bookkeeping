import pytest
import main


@pytest.fixture(autouse=True)
def reset_state():
    main.DB.clear()
    main.CONTEXT['round'] = 0
    main.CONTEXT['map'] = None
    main.CONTEXT['size'] = None
    main.CONTEXT['balance'] = None
    main.CONTEXT['team'] = None
    yield
    main.DB.clear()


@pytest.fixture
def client():
    main.app.config.update(TESTING=True)
    with main.app.test_client() as c:
        yield c
