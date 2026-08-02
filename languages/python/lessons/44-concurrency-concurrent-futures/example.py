from concurrent.futures import ThreadPoolExecutor

def run_task(fn, arg):
    with ThreadPoolExecutor(max_workers=1) as ex:
        return ex.submit(fn, arg).result()

if __name__ == '__main__': print(run_task(lambda x: x*2, 21))
