import requests
from helpers.blogs_poems_queries import blog_query, poem_query
from helpers.save_to_json import save_to_json
from helpers.api_urls import API_URLS
from helpers.custom_errors import OperationFailedError

QUERY = f"""
query{{  
    getBlogs{blog_query}
    getPoems{poem_query}
}}
"""


def get_all_blogs_poems():
    req = requests.post(API_URLS.graphql, json={"query": QUERY}, timeout=15)
    res = req.json()
    if req.ok:
        save_to_json("all_blogs", res["data"]["getBlogs"])
        save_to_json("all_poems", res["data"]["getPoems"])
        return
    print(res)
    raise OperationFailedError("get_all_blogs_poems failed")
