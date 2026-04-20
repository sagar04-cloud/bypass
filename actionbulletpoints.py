summarizer = None
summarizer_error = None

def get_summarizer():
    global summarizer, summarizer_error
    if summarizer is not None:
        return summarizer
    if summarizer_error is not None:
        return None

    try:
        from transformers import pipeline
        summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
        return summarizer
    except Exception as e:
        summarizer_error = f"Summarizer unavailable: {e}"
        return None

def summarize_text(text):
    """
    Summarize a long text into bullet points.
    Falls back to extractive summarization if abstractive model is unavailable.
    Returns a list of bullet points.
    """
    if not text or text.strip() == "":
        return ["No text to summarize"]

    model = get_summarizer()
    
    # Try abstractive summarization first
    if model is not None:
        try:
            max_chunk = 1000
            chunks = [text[i:i+max_chunk] for i in range(0, len(text), max_chunk)]
            bullet_points = []
            for chunk in chunks:
                summary = model(chunk, max_length=160, min_length=25, do_sample=False)
                bullet_points.append(summary[0]['summary_text'])
            
            final_points = []
            for point in bullet_points:
                sentences = point.split(". ")
                for s in sentences:
                    if s.strip():
                        final_points.append(s.strip())
            return final_points
        except Exception as e:
            pass  # Fall through to extractive approach
    
    # Fallback: extractive summarization using sentence splitting
    sentences = text.replace(".", ".\n").split("\n")
    sentences = [s.strip() for s in sentences if s.strip() and len(s.strip()) > 10]
    
    if not sentences:
        return ["Unable to extract summaries from transcript."]
    
    # Select every Nth sentence to create bullet points (simple extractive approach)
    step = max(1, len(sentences) // 5)  # Aim for ~5 bullet points
    bullet_points = [s for i, s in enumerate(sentences) if i % step == 0]
    
    return bullet_points if bullet_points else ["No summaries could be extracted."]
