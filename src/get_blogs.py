"""Get Blogs module"""

import requests
from helpers.api_urls import API_URLS

QUERY = """
query{
    getBlogs(by:"san.dra_"){
        id
        title
        description
        content
        author{
            name
            username
        }
    }
}
"""

payload = {"query": QUERY}


def get_blogs():
    """function to query getBlogs()"""
    r = requests.post(API_URLS.graphql, json=payload, timeout=2)
    print(r.status_code)
    if r.status_code == 200:
        print(r.json())


if __name__ == "__main__":
    get_blogs()
