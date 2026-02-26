from redis import Redis
from rq import Queue

"""
RQ (Redis Queue) is a simple job queue built on top of Redis.

It lets you:
    enqueue Python functions
    process them asynchronously in workers
"""

queue = Queue(connection=Redis(
    host="localhost",
    port=6379
))