import os, socket
from flask import Flask
import redis

VERSIE = "v1"
app = Flask(__name__)
r = redis.Redis(host=os.getenv("REDIS_HOST", "redis"), port=6379, socket_timeout=1)

@app.route("/")
def index():
    count = r.incr("hits")
    return f"[{VERSIE}] Hallo vanaf pod {socket.gethostname()} - bezoek #{count}\n"

@app.route("/health")
def health():
    return "ok"

@app.route("/ready")
def ready():
    try:
        r.ping()
        return "ready"
    except redis.RedisError:
        return "redis onbereikbaar", 503

@app.route("/belast")
def belast():
    x = 0
    for i in range(3_000_000):
        x += i * i
    return f"klaar op {socket.gethostname()}\n"