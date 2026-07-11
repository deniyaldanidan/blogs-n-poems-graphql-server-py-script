import concurrent.futures as cfutures
import time
import json
from mutations.create_blog import create_blog
from mutations.create_poem import create_poem
from queries.get_all_blogs_poems import get_all_blogs_poems


def phase_2():
    with open("inputs/blogs.json", encoding="utf-8", mode="r") as blgs_datas:
        blogs_of_users = json.load(blgs_datas)
        with cfutures.ThreadPoolExecutor() as executor:
            for blog_user in blogs_of_users:
                for blog in blogs_of_users[blog_user]:
                    executor.submit(create_blog, blog_user, blog)
    with open("inputs/poems.json", encoding="utf-8", mode="r") as poems_datas:
        poems_of_users = json.load(poems_datas)
        with cfutures.ThreadPoolExecutor() as executor:
            for poem_user in poems_of_users:
                for poem in poems_of_users[poem_user]:
                    executor.submit(create_poem, poem_user, poem)
    print("Created blogs and poems, Sleeping for 3 seconds")
    time.sleep(3)
    get_all_blogs_poems()
    print("End of PHASE_2, sleeping for 3 seconds")
    time.sleep(3)
