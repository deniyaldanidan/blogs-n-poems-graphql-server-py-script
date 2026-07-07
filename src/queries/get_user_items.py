from requests import Session
from helpers.blogs_poems_queries import (
    blog_query,
    poem_query,
    my_blog_query,
    my_poem_query,
)
from decorators.login_dec import login_dec
from helpers.save_to_json import save_to_json
from helpers.api_urls import API_URLS
from helpers.custom_errors import OperationFailedError


def get_user_items_query(is_blogger: bool, is_poet: bool) -> str:
    query = f"""
    query{{
        getMyLikedBlogs{blog_query}
        
        getMyLikedPoems{poem_query}
        
        getMyBlogComments{{
            id
            blogId
            commentContent
            createdAt
            updatedAt
            blog{blog_query}
        }}
        
        getMyPoemComments{{
            id
            poemId
            commentContent
            createdAt
            updatedAt
            poem{poem_query}
        }}
        {f"getMyBlogs{my_blog_query}" if is_blogger else ""}
        {f"getMyPoems{my_poem_query}" if is_poet else ""}
    }}
    """
    return query


@login_dec
def get_user_items(user):
    user_roles = user["role"]
    is_blogger = "blogger" in user_roles
    is_poet = "poet" in user_roles
    query = get_user_items_query(is_blogger, is_poet)
    s: Session = user["session"]
    rq = s.post(API_URLS.graphql, json={"query": query})
    res = rq.json()
    if rq.ok:
        save_to_json(f"{user["username"]}-user-items", res["data"])
        return
    print(res)
    raise OperationFailedError(f"{user["username"]} : get_user_items failed")
