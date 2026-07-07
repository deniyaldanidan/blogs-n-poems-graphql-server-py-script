# from auth.user_login import login
from helpers import api_urls, get_success_obj
from helpers.custom_errors import OperationFailedError
from decorators.login_dec import login_dec
from decorators.success_obj_logger_dec import success_obj_logger_dec


@login_dec
@success_obj_logger_dec
def like_blog(user: str, blog_id: int):
    """
    Like Blog fn

    Args:
        name: name of the user who needs to logIn
        blog_id: Id of the blog to LIKE/UNLIKE
    """

    # user_cred = get_user.get_user(user["name"])
    # print(USER_CRED)
    # s = login(**user_cred[0])

    mutation = """
    mutation likeBlogTest($blogId: Int!) {
        likeBlog(blogid: $blogId){
            success
            message
        }
    } 
    """
    s = user["session"]
    variables = {"blogId": blog_id}
    req = s.post(
        api_urls.API_URLS.graphql, json={"query": mutation, "variables": variables}
    )
    res = req.json()
    if req.ok:
        # print(req.json())
        # return {
        #     "username": user["username"].upper(),
        #     "message": res["data"]["likeBlog"]["message"],
        # }
        return get_success_obj.get_success_obj(
            username=user["username"], message=res["data"]["likeBlog"]["message"]
        )

    print(res)
    raise OperationFailedError("Like Blog Operation failed")


# like_blog("cindy cole", 2)
