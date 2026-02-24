import os
from pathlib import Path
import environ

env = environ.Env(
    DEBUG=(bool, False),
    NEO4J_BOLT_URL=(str, 'bolt://neo4j:7687'),
    NEO4J_USERNAME=(str, 'neo4j'),
    NEO4J_PASSWORD=(str, 'hylian_password'),
    CORS_ALLOWED_ORIGINS=(list, ['http://localhost:3000']),
)

BASE_DIR = Path(__file__).resolve().parent.parent.parent

SECRET_KEY = 'django-insecure-sheikah-slate-secret-key'

DEBUG = env('DEBUG')

ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.contenttypes',
    'django.contrib.auth',
    'rest_framework',
    'corsheaders',
    'apps.ingredients',
    'apps.recipes',
    'apps.expedition',
    'apps.core',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.common.CommonMiddleware',
]

ROOT_URLCONF = 'config.urls'

WSGI_APPLICATION = 'config.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Neo4j Neomodel config
from neomodel import config as neo_config
neo_config.DATABASE_URL = env('NEO4J_BOLT_URL')
# Neomodel user/pass are usually inside Bolt URL: bolt://user:pass@host:port
# If not, we can adjust. The vibe plan says standard bolt://host:port and user/pass separate.
# Actually Neomodel expects bolt://user:password@host:port
bolt_url = env('NEO4J_BOLT_URL').replace('bolt://', f"bolt://{env('NEO4J_USERNAME')}:{env('NEO4J_PASSWORD')}@")
neo_config.DATABASE_URL = bolt_url

CORS_ALLOWED_ORIGINS = env('CORS_ALLOWED_ORIGINS')

REST_FRAMEWORK = {
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
}
