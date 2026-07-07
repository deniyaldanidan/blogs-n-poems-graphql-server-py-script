from decorators.login_dec import login_dec
from decorators.success_obj_logger_dec import success_obj_logger_dec
from helpers.custom_errors import NotFoundError, OperationFailedError
from helpers.api_urls import API_URLS
from helpers.get_success_obj import get_success_obj
from requests import Session
import json

mutation = """
mutation submitBloggerRequest($sample: String!){
    applyToBeBlogger(sample: $sample){
        success
        message
    }
}
"""


@login_dec
@success_obj_logger_dec
def submit_blogger_request(user):
    with open("inputs/blog-requests.json", mode="r", encoding="utf-8") as inp_datas:
        content = json.load(inp_datas)
        # print(content)
        foundData = next((x for x in content if x["name"] == user["name"]), None)
        if foundData is None:
            raise NotFoundError(f"No blogger request found for {user["name"]}")
        # print(foundData["name"])
        variables = {"sample": foundData["sample"]}
        s: Session = user["session"]
        # print(s.headers.get("Authorization"))
        req = s.post(API_URLS.graphql, json={"query": mutation, "variables": variables})
        res = req.json()
        if req.ok:
            return get_success_obj(
                username=user["username"],
                message=res["data"]["applyToBeBlogger"]["message"],
            )
        print(res)
        raise OperationFailedError(f"{user["name"]} : submit_blogger_request failed")
