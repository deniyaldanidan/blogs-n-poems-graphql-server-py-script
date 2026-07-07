from decorators.login_dec import login_dec
from decorators.success_obj_logger_dec import success_obj_logger_dec
from requests import Session
from helpers.api_urls import API_URLS
from helpers.custom_errors import OperationFailedError
from helpers.get_success_obj import get_success_obj

mutation = """
mutation createCorrectionReq($data:CorrectionInput!){
    requestCorrectionForPoemOrBlog(data:$data)
}
"""


@login_dec
@success_obj_logger_dec
def admin_create_correction_requests(user, correction_data):
    s: Session = user["session"]
    req = s.post(
        API_URLS.graphql,
        json={"query": mutation, "variables": {"data": correction_data}},
    )
    res = req.json()
    # print(res)
    if req.ok and res["data"] is not None:
        return get_success_obj(
            username=user["username"],
            message=f"{user["username"]} : Correction for {correction_data["contentType"]} id : {correction_data["contentId"]} is Created ID: {res["data"]["requestCorrectionForPoemOrBlog"]}",
        )
    print(res)
    raise OperationFailedError(f"{user["username"]} : create_correction_request failed")
