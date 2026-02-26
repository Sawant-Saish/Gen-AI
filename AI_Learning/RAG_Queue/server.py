from dotenv import load_dotenv
load_dotenv()


from fastapi import FastAPI, Query
from .clients.rq_clients import queue
from .queues.worker import process_query


app = FastAPI()

@app.get('/')
def root():
    return {"status":'server is up and running'}


@app.post("/chat")
def Chat(
        query: str = Query(..., description=" The hat query of the user.")
):
    job = queue.enqueue(process_query, query)
    return {"status": "Queued" , "job_id":job.id}