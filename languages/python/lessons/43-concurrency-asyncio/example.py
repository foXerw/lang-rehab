async def async_double(n): return n * 2

if __name__ == '__main__':
    import asyncio
    print(asyncio.run(async_double(21)))
