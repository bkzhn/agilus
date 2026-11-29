from os import environ

from dotenv import load_dotenv

load_dotenv()

def _get_env_boolean(name: str, default: bool = False) -> bool:
    return environ.get(name, str(default)).lower() in ('true', '1', 'yes', 'on')

class Config(object):
    DEBUG = _get_env_boolean('DEBUG')
    SQLALCHEMY_DATABASE_URI = environ.get('DATABASE_URI')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    HOST = environ.get('HOST')
    PORT = environ.get('PORT')

