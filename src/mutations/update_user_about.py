# from auth.user_login import login
from helpers.api_urls import API_URLS
from helpers.get_success_obj import get_success_obj

# from helpers.get_user import get_user
from helpers.custom_errors import OperationFailedError
from decorators.login_dec import login_dec
from decorators.success_obj_logger_dec import success_obj_logger_dec

MUTATION = """
mutation updateUserInfo($about:String!){
    editUserInfo(about: $about){
        success
        message
    }
}
"""


@login_dec
@success_obj_logger_dec
def update_user_about(user):
    # print(user)
    variables_dict = {"about": user["about"]}
    # variables_dict = {"about": "1"}
    sess = user["session"]
    req = sess.post(
        API_URLS.graphql, json={"query": MUTATION, "variables": variables_dict}
    )
    res = req.json()
    # print(res)
    if (
        res["data"] is not None
        and res["data"]["editUserInfo"] is not None
        and res["data"]["editUserInfo"]["success"]
    ):
        # print(f"{user["name"]}: {res["data"]["editUserInfo"]["message"]}")
        # return {
        #     "username": user["username"].upper(),
        #     "message": res["data"]["editUserInfo"]["message"],
        # }
        return get_success_obj(
            username=user["username"], message=res["data"]["editUserInfo"]["message"]
        )

    print(res["errors"])
    raise OperationFailedError(
        f"{user["name"]}: update_user_about failed with status_code {req.status_code}"
    )
