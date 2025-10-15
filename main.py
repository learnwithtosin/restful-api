from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional


app = FastAPI()

class Post(BaseModel):
    id: int
    title: str
    content: str
    author: str
    
class PostCreate(BaseModel):
    id: int
    title: str
    content: str
    author: str

posts_db = {
    1: {"title": "Minimum Wage", "content": "Wage now 77k Monthly", "author": "Seun Channels"},
    2: {"title": "Tax Raise", "content": "Federal Government raises tax 20 percent across the booard", "author": "Taiwo Oyedele"},
    3: {"title": "Presidential Pardon", "content": "Executive order pardon of 77 inmates, list causes uproar!", "author": "Oseni Rufai"}
}

@app.post("/posts")
def create_post(post: PostCreate):
    id = len(posts_db) + 1
    posts_db[id] = {"title": post.title, "content": post.content, "author": post.author}
    return post

@app.get("/posts")
def get_posts():
    return posts_db

@app.get("/posts/{post_id}")
def get_post(post_id: int):
    if id in posts_db:
        return posts_db[post_id]
    raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "not found")

@app.get("/posts/{post_id}")
def get_author(post_id: int, author: str):
    if post_id in posts_db:
        return {
            "success": True,
            "message": posts_db[post_id][author]
        }


@app.put("/posts/{post_id}")
def update_post(post_id: int, update_post: PostCreate):
    for post in posts_db:
        if post == post_id:
            posts_db[post]["title"] = update_post.title
            posts_db[post]["content"] = update_post.content
            posts_db[post]["author"] = update_post.author
            return post
    raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "post not found")

@app.delete("/posts/{post_id}")
def delete_post(post_id: int):
    for post in posts_db:
        if post == post_id:
            del post["id"]
            return {"message": "post deleted successfully"}