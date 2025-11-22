import os
import redis

redis_host = os.getenv('REDIS_HOST', 'redis')
redis_port = int(os.getenv('REDIS_PORT', 6379))

redis_client = redis.Redis(host=redis_host, port=redis_port, db=0)

def rate_limit(ip, limit=5, period=60):
    key = f"rate-limit:{ip}"

    current = redis_client.get(key)

    if current and int(current) >= limit:
        return False

    pipe = redis_client.pipeline()
    pipe.incr(key)
    pipe.expire(key, period)
    pipe.execute()

    return True
