
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from datetime import datetime, timezone
from uuid import uuid4

app = FastAPI()

posts = []

# Models
class PostCreate(BaseModel):
    title: str
    author: str
    content: str
    published_at: Optional[datetime] = None
    published: bool = False


class Post(PostCreate):
    id: str
    created_at: datetime


@app.get("/")
def read_root():
    return {"welcome": "Welcome to my API"}


# GET ALL POSTS
@app.get("/posts")
def get_posts():
    return posts


# CREATE POST
@app.post("/posts", response_model=Post)
def save_post(post: PostCreate):

    new_post = Post(
        id=str(uuid4()),
        title=post.title,
        author=post.author,
        content=post.content,
        created_at=datetime.now(timezone.utc),
        published_at=post.published_at,
        published=post.published
    )

    posts.append(new_post.model_dump())

    return new_post


# GET POST BY ID
@app.get("/posts/{post_id}")
def get_post(post_id: str):

    for post in posts:
        if post["id"] == post_id:
            return post

    raise HTTPException(status_code=404, detail="Item not found")


# DELETE POST
@app.delete("/posts/{post_id}")
def delete_post(post_id: str):

    for index, post in enumerate(posts):
        if post["id"] == post_id:
            posts.pop(index)
            return {"message": "Post has been deleted successfully"}

    raise HTTPException(status_code=404, detail="Item not found")


# UPDATE POST
@app.put("/posts/{post_id}")
def update_post(post_id: str, updated_post: PostCreate):

    for index, post in enumerate(posts):
        if post["id"] == post_id:

            posts[index].update(
                updated_post.model_dump()
            )

            return posts[index]

    raise HTTPException(status_code=404, detail="Item not found")
