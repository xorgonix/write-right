# app/routers/style.py
from fastapi import APIRouter, Request, Depends, Form, HTTPException
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.openai_utils import analyze_tone_and_vocabulary, analyze_sentence_structure_and_punctuation, analyze_formatting_and_common_themes, synthesize_style_guide, analyze_words_and_phrases, call_llm
from fastapi.responses import HTMLResponse
from fastapi.responses import RedirectResponse
from app.models import StyleDoc 
import asyncio
import markdown
import time
import json

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def convert_markdown_to_html(markdown_text):
    # Convert Markdown text to HTML using the Markdown library
    html_content = markdown.markdown(markdown_text)
    return html_content        
        

@router.get("/create", response_class=HTMLResponse)
async def get_create_style(request: Request):
    return templates.TemplateResponse("create_style.html", {"request": request, "user": request.state.user})

@router.post("/create", response_class=HTMLResponse)
async def post_create_style(request: Request, db: Session = Depends(get_db), user_text: str = Form(...), name: str = Form(...)):
    if not user_text:
        raise HTTPException(status_code=400, detail="Text input is required.")
    
    # Analyze the user text
    tone_vocabulary, tone_vocabulary_tokens_input, tone_vocabulary_tokens_output, tone_vocabulary_tokens_total, tone_vocabulary_time_taken = await analyze_tone_and_vocabulary(user_text)
    sentence_structure_punctuation, sentence_structure_tokens_input, sentence_structure_tokens_output, sentence_structure_tokens_total, sentence_structure_time_taken = await analyze_sentence_structure_and_punctuation(user_text)
    formatting_themes, formatting_themes_tokens_input, formatting_themes_tokens_output, formatting_themes_tokens_total, formatting_themes_time_taken = await analyze_formatting_and_common_themes(user_text)
    words_and_phrases, words_and_phrases_tokens_input, words_and_phrases_tokens_output, words_and_phrases_tokens_total, words_and_phrases_time_taken = await analyze_words_and_phrases(user_text)

    
    # Synthesize the style guide
    style_guide, style_guide_tokens_input, style_guide_tokens_output, style_guide_tokens_total, style_guide_time_taken = await synthesize_style_guide(tone_vocabulary, sentence_structure_punctuation, formatting_themes, words_and_phrases)
    
    # Save the analyzed data to the database
    style_doc = StyleDoc(
        user_id=request.state.user.id,  # Assuming you have user information in the request state
        name=name,
        document=user_text,
        tone_vocabulary=tone_vocabulary,
        tone_vocabulary_tokens_input=tone_vocabulary_tokens_input,
        tone_vocabulary_tokens_output=tone_vocabulary_tokens_output,
        tone_vocabulary_tokens_total=tone_vocabulary_tokens_total,
        tone_vocabulary_time_taken=tone_vocabulary_time_taken,
        sentence_structure=sentence_structure_punctuation,
        sentence_structure_tokens_input=sentence_structure_tokens_input,
        sentence_structure_tokens_output=sentence_structure_tokens_output,
        sentence_structure_tokens_total=sentence_structure_tokens_total,
        sentence_structure_time_taken=sentence_structure_time_taken,
        formatting_themes=formatting_themes,
        formatting_themes_tokens_input=formatting_themes_tokens_input,
        formatting_themes_tokens_output=formatting_themes_tokens_output,
        formatting_themes_tokens_total=formatting_themes_tokens_total,
        formatting_themes_time_taken=formatting_themes_time_taken,
        words_and_phrases=words_and_phrases,
        words_and_phrases_tokens_input=words_and_phrases_tokens_input,
        words_and_phrases_tokens_output=words_and_phrases_tokens_output,
        words_and_phrases_tokens_total=words_and_phrases_tokens_total,
        words_and_phrases_time_taken=words_and_phrases_time_taken,
        style_guide=style_guide,
        style_guide_tokens_input=style_guide_tokens_input,
        style_guide_tokens_output=style_guide_tokens_output,
        style_guide_tokens_total=style_guide_tokens_total,
        style_guide_time_taken=style_guide_time_taken,
        # Save other details if necessary
    )
    db.add(style_doc)
    db.commit()
    db.refresh(style_doc)
    
    # Convert the markdown content to HTML
    tone_vocabulary_html = markdown.markdown(tone_vocabulary)
    sentence_structure_punctuation_html = markdown.markdown(sentence_structure_punctuation)
    formatting_themes_html = markdown.markdown(formatting_themes)
    words_and_phrases_html = markdown.markdown(words_and_phrases)
    style_guide_html = markdown.markdown(style_guide)
    
    return templates.TemplateResponse("style_guide.html", {
        "request": request,
        "tone_vocabulary": tone_vocabulary_html,
        "sentence_structure_punctuation": sentence_structure_punctuation_html,
        "formatting_themes": formatting_themes_html,
        "words_and_phrases": words_and_phrases_html,
        "style_guide": style_guide_html,
        "user": request.state.user
    })

@router.get("/styles", response_class=HTMLResponse)
async def list_styles(request: Request, db: Session = Depends(get_db)):
    styles = db.query(StyleDoc).all()
    #print all the style ids
    for style in styles:
        print("---------------------------------->>>", style.id)
        
    return templates.TemplateResponse("list_styles.html", {
        "request": request,
        "styles": styles,
        "user": request.state.user
    })
    
    
@router.get("/styles/{style_id}", response_class=HTMLResponse)
async def get_style(request: Request, style_id: int, db: Session = Depends(get_db)):
    style = db.query(StyleDoc).filter(StyleDoc.id == style_id).first()
    if not style:
        raise HTTPException(status_code=404, detail="Style guide not found")

    # Convert the markdown content to HTML
    tone_vocabulary_html = markdown.markdown(style.tone_vocabulary)
    sentence_structure_punctuation_html = markdown.markdown(style.sentence_structure)
    formatting_themes_html = markdown.markdown(style.formatting_themes)
    words_and_phrases_html = markdown.markdown(style.words_and_phrases)
    style_guide_html = markdown.markdown(style.style_guide)

    return templates.TemplateResponse("style_detail.html", {
        "request": request,
        "style": style,
        "tone_vocabulary": tone_vocabulary_html,
        "sentence_structure_punctuation": sentence_structure_punctuation_html,
        "formatting_themes": formatting_themes_html,
        "words_and_phrases": words_and_phrases_html,
        "style_guide": style_guide_html,
        "user": request.state.user
    })    
    
@router.get("/styles/{style_id}/update", response_class=HTMLResponse)
async def get_update_style(request: Request, style_id: int, db: Session = Depends(get_db)):
    style = db.query(StyleDoc).filter(StyleDoc.id == style_id).first()
    if not style:
        raise HTTPException(status_code=404, detail="Style guide not found")

    return templates.TemplateResponse("update_styles.html", {
        "request": request,
        "style": style,
        "user": request.state.user
    })
    
@router.post("/styles/{style_id}/update", response_class=HTMLResponse)
async def update_style(
    request: Request, 
    style_id: int, 
    db: Session = Depends(get_db),
    name: str = Form(...),
    document: str = Form(...),
    tone_vocabulary: str = Form(...),
    sentence_structure: str = Form(...),
    formatting_themes: str = Form(...),
    words_and_phrases: str = Form(...),
    style_guide: str = Form(...)
):
    style = db.query(StyleDoc).filter(StyleDoc.id == style_id).first()
    if not style:
        raise HTTPException(status_code=404, detail="Style guide not found")
    
    # Apply form data to the existing StyleDoc object
    style.name = name
    style.document = document
    style.tone_vocabulary = tone_vocabulary
    style.sentence_structure = sentence_structure
    style.formatting_themes = formatting_themes
    style.words_and_phrases = words_and_phrases
    style.style_guide = style_guide

    # Commit the changes to the database
    db.commit()
    db.refresh(style)

    # Redirect or send a response
    # Redirect to the GET route that displays the style guide
    return RedirectResponse(url=f"/style/styles/{style_id}", status_code=303)


@router.post("/style/test", response_class=HTMLResponse)
async def test_styles(request: Request, style_ids: list[int] = Form(...), db: Session = Depends(get_db)):
    styles = db.query(StyleDoc).filter(StyleDoc.id.in_(style_ids)).all()
    return templates.TemplateResponse("test_styles.html", {
        "request": request,
        "styles": styles,
        "user": request.state.user
    })
    
@router.post("/style/execute_tests", response_class=HTMLResponse)
async def execute_tests(
    request: Request, 
    prompt: str = Form(...), 
    models: list[str] = Form(...), 
    style_ids: list[int] = Form(...), 
    db: Session = Depends(get_db)):
    
    styles = db.query(StyleDoc).filter(StyleDoc.id.in_(style_ids)).all()
    
    # Initialize a dictionary to store results
    results = {}
    
    for style in styles:
        print("---------------------------------->>>", style.id)
        # Get the style guide text from the database
        style_guide = db.query(StyleDoc).filter(StyleDoc.id == style.id).first()
        style_name = style_guide.name

        # Initialize nested dictionary for this style
        if style.id not in results:
            results[style.id] = {}

        # For each model, call the LLM function
        for model in models:
            print("Current model: ", model)
            print("Current style guide: ", style_guide.style_guide[:20])  # Example print to confirm data
            print("prompt: ", prompt)
            # Call the LLM function and store the results
            # Ensure that the call_llm function is properly defined and imported
            messages = [
                {"role": "system", "content": "You are a skilled writer, and will use then following style guide faithfilly.  Obey all the instructions in this style guide. Style_guide: " + style_guide.style_guide},
                {"role": "user", "content": prompt} 
            ]
            result = await call_llm(messages, model, temperature=0.7, max_tokens=1000, frequency_penalty=0, presence_penalty=0)
            narrative = result[0] 
            #_, tuple_str = result.split('\t', 1)
            
            #extract the text and format markdown
            result = convert_markdown_to_html(narrative)
            
            results[style.id][model] = result
            
    output_data = {
        "prompt": prompt,
        "styles": results,
        "models": models
        }
    
    with open("test_results.json", "w") as json_file:
        json.dump(output_data, json_file, indent=4)
    
    return templates.TemplateResponse("test_results.html", {
        "prompt": prompt,
        "request": request,
        "results": results,
        "styles": styles,
        "models": models
    })

