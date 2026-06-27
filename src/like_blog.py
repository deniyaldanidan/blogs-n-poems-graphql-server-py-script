from auth.user_login import login
from helpers import user_credentials, api_urls
from helpers.custom_errors import UserDoesnotExistError, OperationFailedError


def like_blog(name: str, blog_id: int):
    """
    Like Blog fn

    Args:
        name: name of the user who needs to logIn
        blog_id: Id of the blog to LIKE/UNLIKE
    """

    # Check if the name exists in the user_credentials dictionary
    if name not in user_credentials.USER_CREDENTIALS:
        raise UserDoesnotExistError("User Credential does not exist")
    user_cred = user_credentials.USER_CREDENTIALS[name]
    # print(USER_CRED)
    s = login(**user_cred)

    mutation = """
    mutation likeBlogTest($blogId: Int!) {
        likeBlog(blogid: $blogId){
            success
            message
        }
    } 
    """

    variables = {"blogId": blog_id}
    req = s.post(
        api_urls.API_URLS.graphql, json={"query": mutation, "variables": variables}
    )
    if req.ok:
        print(req.json())
    else:
        print(req.json())
        raise OperationFailedError("Like Blog Operation failed")


# like_blog("cindy cole", 2)
