def analyze(text):
    risks = []
    if "termination" in text.lower():
        risks.append("Termination clause detected")
    return risks