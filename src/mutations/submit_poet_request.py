from helpers.custom_errors import NotFoundError, OperationFailedError
from helpers.api_urls import API_URLS
from helpers.get_success_obj import get_success_obj
from decorators.login_dec import login_dec
from decorators.success_obj_logger_dec import success_obj_logger_dec
import json
from requests import Session

mutation = """
mutation submitPoetRequest($sample: String!){
    applyToBePoet(sample: $sample){
        success
        message
    }
}
"""


@login_dec
@success_obj_logger_dec
def submit_poet_request(user):
    with open("inputs/poet-requests.json", encoding="utf-8", mode="r") as input_data:
        content = json.load(input_data)
        foundData = next((x for x in content if x["name"] == user["name"]), None)
        if foundData is None:
            raise NotFoundError(f"No poet request found for {user["name"]}")
        variables = {"sample": foundData["sample"]}
        s: Session = user["session"]
        req = s.post(API_URLS.graphql, json={"query": mutation, "variables": variables})
        res = req.json()
        if req.ok:
            return get_success_obj(
                username=user["username"],
                message=res["data"]["applyToBePoet"]["message"],
            )
        print(res)
        raise OperationFailedError(f"{user["username"]} : submit_poet_request failed")
