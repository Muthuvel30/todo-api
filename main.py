import json
from llm import ask_llm
import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException

app=FastAPI()

conn=sqlite3.connect("tasks.db")
cursor=conn.cursor()
class Taskcreate(BaseModel):
    text:str

@app.get("/")
def read_root():
    return {"message": "Hello"}
@app.get("/tasks")
def get_task():
    conn=sqlite3.connect("tasks.db")
    cursor=conn.cursor()
    cursor.execute("Select * from tasks")
    rows=cursor.fetchall()
    conn.close()
    result=[]
    for row in rows:
        dic={"id":row[0],"text":row[1],"priority":row[2],"done":bool(row[3])}
        result.append(dic)
    return result
@app.post("/tasks")
def add_task(new:Taskcreate):
    prompt = f"""Extract a task from this input. Return ONLY valid JSON with two fields:
"title" (a short clean task title) and "priority" (one of: low, medium, high).
No other text, no markdown.

Input: {new.text}"""
    raw=ask_llm(prompt)
    try:
        parsed=json.loads(raw)
    except json.JSONDecodeError:
        raise HTTPException(status_code=500,detail="Could not parse AI response")
    conn=sqlite3.connect("tasks.db")
    cursor=conn.cursor()
    cursor.execute("Insert into tasks(text,priority,done) values(?,?,?)",(parsed["title"],parsed["priority"],False))
    conn.commit()
    new_id=cursor.lastrowid
    conn.close()
    return {"id":new_id,"text":parsed["title"],"priority":parsed["priority"],"done":False}
@app.put("/tasks/{task_id}")
def mark_done(task_id:int):
    conn=sqlite3.connect("tasks.db")
    cursor=conn.cursor()
    cursor.execute("update tasks set done=1 where id=?",(task_id,))
    conn.commit()
    if cursor.rowcount==0:
        conn.close()
        raise HTTPException(status_code=404,detail=f"No task with id {task_id}")
    conn.close()
    return{"id":task_id,"done":1}
@app.delete("/tasks/{task_id}")
def del_task(task_id:int):
    conn=sqlite3.connect("tasks.db")
    cursor=conn.cursor()
    cursor.execute("delete from tasks where id=?",(task_id,))
    conn.commit()
    if cursor.rowcount==0:
        conn.close()
        raise HTTPException(status_code=404,detail=f"No task with id {task_id}")
    conn.close()
    return f"task {task_id} is deleted"
    