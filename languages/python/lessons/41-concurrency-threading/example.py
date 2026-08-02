import threading

def run_in_thread(fn):
    t = threading.Thread(target=fn)
    t.start(); t.join()
    return True

if __name__ == '__main__':
    run_in_thread(lambda: print('hello from thread'))
