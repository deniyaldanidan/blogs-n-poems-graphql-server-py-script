author_query = """{
    name
    username
    about
    joinedAt
}
"""

blog_comment_query = f"""{{
  id
  blogId
  commentedBy{author_query}
  commentContent
  createdAt
  updatedAt  
}}
"""

poem_comment_query = f"""{{
  id
  poemId
  commentedBy{author_query}
  commentContent
  createdAt
  updatedAt
}}
"""

blog_query_contents = f"""
  id
  title
  description
  content
  createdAt
  updatedAt
  author{author_query}
"""


blog_query = f"""
{{
  {blog_query_contents}
  likes
  comments {blog_comment_query}
}}
"""

my_blog_query = f"""
{{
  {blog_query_contents}
  likes
  comments {blog_comment_query}
  archive
}}
"""

poem_query_contents = f"""
  id
  title
  content
  createdAt
  updatedAt
  author{author_query}
"""

poem_query = f"""
{{
  {poem_query_contents}
  likes
  comments{poem_comment_query}
}}
"""

my_poem_query = f"""
{{
  {poem_query_contents}
  likes
  comments{poem_comment_query}
  archive
}}
"""
