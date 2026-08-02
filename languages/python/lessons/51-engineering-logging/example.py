import logging

def create_logger(name): return logging.getLogger(name)

if __name__ == '__main__':
    logger = create_logger('app')
    logger.warning('hello')
