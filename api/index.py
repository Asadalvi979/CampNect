# CampNect on Vercel (serverless WSGI).
# Vercel's Python runtime exposes this file as a serverless function and
# routes every request to it via vercel.json. It serves the Django WSGI
# application; WhiteNoise (already in MIDDLEWARE) serves /static/ from the
# files collected at build time. Real-time chat websockets do NOT work on
# Vercel — Daphne/Channels need a persistent process — but the rest of the
# site (pages, auth, OTP, posts, notes) runs over plain HTTP.
import os
import sys

_ROOT = os.path.join(os.path.dirname(__file__), "..")
for _p in (_ROOT, os.path.join(_ROOT, "CampNect_Backend")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "CampNect_Backend.settings")

from CampNect_Backend.wsgi import application

app = application
