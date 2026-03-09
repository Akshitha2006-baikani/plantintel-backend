def chatbot_response(query):
    q = query.lower()

    if "bacterial blight" in q:
        return "Bacterial blight is caused by bacteria and spreads in high humidity. Use resistant varieties and copper fungicides."

    if "fertilizer" in q and "rice" in q:
        return "For rice, apply DAP during early stages and urea during tillering."

    if "rain" in q:
        return "If rain is expected, avoid irrigation and ensure proper drainage."

    if "disease" in q:
        return "Upload a leaf image using the disease detector for accurate results."

    return "Please ask about crops, diseases, fertilizers, or weather precautions."