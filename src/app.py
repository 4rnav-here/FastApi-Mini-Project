from fastapi import FastAPI, HTTPException
from src.schemas import PostCreate, PostResponse

app = FastAPI()


text_posts = {
    1: {"title": "New Post", "content": "cool test post"},
    2: {"title": "Tech Trends", "content": "Exploring the latest advancements in AI and software development."},
    3: {"title": "Morning Thoughts", "content": "Starting the day with a fresh mindset and clear goals."},
    4: {"title": "Travel Diary", "content": "Visited a beautiful mountain town and enjoyed the scenery."},
    5: {"title": "Coding Journey", "content": "Learned about REST APIs and built a small backend project."},
    6: {"title": "Book Review", "content": "Recently finished a fascinating book on productivity and habits."},
    7: {"title": "Fitness Update", "content": "Completed a challenging workout and feeling energized."},
    8: {"title": "Weekend Plans", "content": "Looking forward to relaxing and working on personal projects."},
    9: {"title": "Food Adventures", "content": "Tried a new recipe today and it turned out surprisingly well."},
    10: {"title": "Project Launch", "content": "Successfully deployed a side project and shared it with friends."},
    11: {"title": "Learning Notes", "content": "Spent time understanding databases and indexing strategies."}
}

#Hi this is to test the reloader
@app.get("/hello-world")
def hello_world():
    return {"message": "Hello, World!"}


@app.get("/posts")
def get_all_posts(limit: int = None):
    if limit:
        return list(text_posts.values())[:limit]
    return text_posts

@app.get("/posts/{id}")
def get_post_by_id(id: int):
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found")
    
    return text_posts.get(id)

@app.post("/posts")
def create_post(post: PostCreate) -> PostResponse:
    new_post = {"title": post.title, "content": post.content} 
    text_posts[max(text_posts.keys())+1] = new_post
    return PostResponse(**new_post)

@app.delete("/posts/{id}")
def delete_post(id: int):
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found")
    
    del text_posts[id]
    return {"message": "Post deleted successfully"}