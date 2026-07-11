import concurrent.futures as cfutures
import json
import time
from random import choice
from helpers.user_credentials import USER_CREDENTIALS
from mutations.like_blog import like_blog
from mutations.like_poem import like_poem
from mutations.add_blog_comment import add_blog_comment
from mutations.add_poem_comment import add_poem_comment
from queries.get_user_items import get_user_items
from queries.get_all_blogs_poems import get_all_blogs_poems


def phase_5():
    with open("outputs/all_blogs.json", mode="r", encoding="utf-8") as blog_datas:
        blogs = json.load(blog_datas)

    with open("outputs/all_poems.json", mode="r", encoding="utf-8") as poem_datas:
        poems = json.load(poem_datas)

    with open(
        "inputs/blog-comments.json", mode="r", encoding="utf-8"
    ) as blog_comment_datas:
        blog_comments = json.load(blog_comment_datas)

    with open(
        "inputs/poem-comments.json", mode="r", encoding="utf-8"
    ) as poem_comment_datas:
        poem_comments = json.load(poem_comment_datas)

    blog_ids = [int(x["id"]) for x in blogs]
    poem_ids = [int(x["id"]) for x in poems]
    users = list(USER_CREDENTIALS)

    # * like-blogs/like-poems - I need 30 actions to happen
    with cfutures.ThreadPoolExecutor() as executor:
        for _ in range(0, 25):
            executor.submit(like_blog, choice(users), choice(blog_ids))
            executor.submit(like_poem, choice(users), choice(poem_ids))
            executor.submit(
                add_blog_comment,
                choice(users),
                {"id": choice(blog_ids), "comment": choice(blog_comments)},
            )
            executor.submit(
                add_poem_comment,
                choice(users),
                {"id": choice(poem_ids), "comment": choice(poem_comments)},
            )

    #  like-poems - I need 20 like-actions to happen
    # for i in range(0, 25):

    #  comment-blogs - I need 25 blog-comment-actions to happen
    # for i in range(0, 25):

    # comment-poems - I need 30 user-comment-actions to happen
    # for i in range(0, 30):

    print("Comments & likes actions are done, Sleeping for 4 seconds")
    time.sleep(4)
    get_all_blogs_poems()
    with cfutures.ThreadPoolExecutor() as executor:
        executor.map(get_user_items, users)
    print("End of PHASE_5")
