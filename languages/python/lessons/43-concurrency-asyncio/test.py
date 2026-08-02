import asyncio
from exercise import async_double

def test_async_double():
    assert asyncio.run(async_double(21)) == 42
