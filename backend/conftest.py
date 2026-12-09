"""Fixtures comuns dos testes do backend."""

import pytest
from rest_framework.test import APIClient


@pytest.fixture
def api() -> APIClient:
    return APIClient()


@pytest.fixture(autouse=True)
def _limpar_cache():
    from django.core.cache import cache

    cache.clear()
    yield
    cache.clear()
