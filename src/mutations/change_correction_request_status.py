from typing import Literal
from requests import Session
from decorators.login_dec import login_dec
from decorators.success_obj_logger_dec import success_obj_logger_dec
from helpers.custom_errors import OperationFailedError
from helpers.api_urls import API_URLS
from helpers.get_success_obj import get_success_obj

MUTATION = """
mutation chgCorrectionReqStatus($id:Int!, $status:CorrectionStatusInputEnum!){
    changeCorrectionReqStatus(id:$id, status:$status){
        success
        message
    }
}
"""


@login_dec
@success_obj_logger_dec
def change_correction_request_status(
    user, request_id: int, new_status: Literal["corrected", "declined"]
):
    s: Session = user["session"]
    req = s.post(
        API_URLS.graphql,
        json={"query": MUTATION, "variables": {"id": request_id, "status": new_status}},
    )
    res = req.json()
    if req.ok:
        return get_success_obj(
            username=user["username"],
            message=res["data"]["changeCorrectionReqStatus"]["message"],
        )
    print(res["errors"])
    raise OperationFailedError(
        f"{user["username"]} : change_correction_request_status {request_id} failed"
    )
