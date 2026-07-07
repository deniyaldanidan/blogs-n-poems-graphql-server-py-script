"""Get Blogs module"""

import requests
from helpers.api_urls import API_URLS

author_query = """{
    name
    username
    about
    joinedAt
}
"""

blog_comment_query = f"""{{
  id
  blogId
  commentedBy{author_query}
  commentContent
  createdAt
  updatedAt  
}}
"""

blog_query = f"""
{{
  id
  title
  description
  content
  createdAt
  updatedAt
  author{author_query}
  likes
  comments {blog_comment_query}  
}}
"""


QUERY = f"""
query{{
    getBlogs{blog_query}
}}
"""

payload = {"query": QUERY}


def get_blogs():
    """function to query getBlogs()"""
    r = requests.post(API_URLS.graphql, json=payload, timeout=2)
    print(r.status_code)
    if r.status_code == 200:
        print(r.json())
        return
    print(r.json())


if __name__ == "__main__":
    get_blogs()
