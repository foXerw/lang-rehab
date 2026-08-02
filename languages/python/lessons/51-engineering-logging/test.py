from exercise import create_logger
import logging

def test_logger():
    logger = create_logger('test')
    assert isinstance(logger, logging.Logger)
    assert logger.name == 'test'
