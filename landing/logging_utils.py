# from elasticsearch import Elasticsearch
# import os
# from datetime import datetime
#
# es_host = os.getenv('ELASTICSEARCH_HOST', 'elasticsearch')
# es_port = os.getenv('ELASTICSEARCH_PORT', '9200')
#
# es = Elasticsearch([f'http://{es_host}:{es_port}'])
#
# def log_request_to_elasticsearch(data: dict):
#     data['timestamp'] = datetime.utcnow().isoformat()
#     es.index(index='request_logs', document=data)

# logging_utils.py
import os
import datetime
from pymongo import MongoClient


def get_mongo_client():


    mongo_host = os.environ.get("MONGO_HOST", "localhost")
    mongo_port = os.environ.get("MONGO_PORT", "27017")

    mongo_url = f"mongodb://{mongo_host}:{mongo_port}/"

    try:
        client = MongoClient(mongo_url)
        db = client["logs_db"]
        return db["request_logs"]
    except Exception as e:
        print("⚠ MongoDB Connection Error:", e)
        return None


collection = get_mongo_client()


def log_request(request):

    if collection is None:
        return

    try:
        log_data = {
            "ip": get_client_ip(request),
            "user_agent": request.META.get("HTTP_USER_AGENT", ""),
            "method": request.method,
            "path": request.path,
            "timestamp": datetime.datetime.utcnow(),
            "headers": dict(request.headers),
            "GET_params": request.GET.dict(),
            "POST_params": request.POST.dict(),
        }
        collection.insert_one(log_data)
    except Exception as e:
        print("⚠ MongoDB Logging Error:", e)


def get_client_ip(request):
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if x_forwarded_for:
        return x_forwarded_for.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR")
