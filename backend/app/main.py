from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="DevOps E4 - Notes API")

class NoteCreate(BaseModel):
    title: str
    content: str

class Note(NoteCreate):
    id: int

notes: list[Note] = []
next_id = 1

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/notes", response_model=Note)
def create_note(payload: NoteCreate):
    global next_id
    note = Note(id=next_id, title=payload.title, content=payload.content)
    notes.append(note)
    next_id += 1
    return note

@app.get("/notes", response_model=list[Note])
def list_notes():
    return notes

@app.put("/notes/{note_id}", response_model=Note)
def update_note(note_id: int, payload: NoteCreate):
    for i, note in enumerate(notes):
        if note.id == note_id:
            notes[i] = Note(id=note_id, title=payload.title, content=payload.content)
            return notes[i]
    raise HTTPException(status_code=404, detail="Note not found")

@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    for i, note in enumerate(notes):
        if note.id == note_id:
            notes.pop(i)
            return {"deleted": True}
    raise HTTPException(status_code=404, detail="Note not found")
