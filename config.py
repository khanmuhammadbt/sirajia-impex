import os
from dotenv import load_dotenv
from sqlalchemy.engine import make_url

load_dotenv()

database_uri = os.environ.get('DATABASE_URL') or os.environ.get('DATABASE_URI')
if database_uri:
    database_url = make_url(database_uri)
    if database_url.drivername == 'postgres':
        database_url = database_url.set(drivername='postgresql')
    if database_url.drivername.startswith('postgresql') and 'sslmode' not in database_url.query:
        database_url = database_url.update_query_dict({'sslmode': 'require'})
    database_uri = database_url.render_as_string(hide_password=False)


class Config:
    SQLALCHEMY_DATABASE_URI = database_uri
    SQLALCHEMY_ENGINE_OPTIONS = (
        {'pool_pre_ping': True, 'pool_recycle': 300}
        if database_uri and database_uri.startswith('postgresql')
        else {}
    )
    SECRET_KEY = os.environ.get('SECRET_KEY')

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    ADMIN_USERNAME = os.environ.get('ADMIN_USERNAME')
    ADMIN_PASSWORD_HASH = os.environ.get('ADMIN_PASSWORD_HASH')
    AUTO_CREATE_SCHEMA = os.environ.get('AUTO_CREATE_SCHEMA', 'true').lower() in {
        '1', 'true', 'yes', 'on',
    }
