from fastapi import FastAPI, Query
from .client.rq_client import queue
from .queues.worker import process_query
app = FastAPI()

@app.get("/")
def read_root():
    return {"status":"server is up and running"}

@app.post("/chat")
def chat(
    query: str = Query(..., description="the query you want to send to the ai")
):
    job= queue.enqueue(process_query, query)

    return {"status":"queued", "job_id": f"{job.id}"}

@app.get("/job-status")
def get_result(job_id: str = Query(..., description="JOB ID of ongoing process")):
    job = queue.fetch_job(job_id=job_id)
    result = job.return_value()

    return {'result':result}

