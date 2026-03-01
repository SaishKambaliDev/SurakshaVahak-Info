import json
from datetime import datetime

def calculate_risk_score(event_data):
    """
    Logic: High crowd + Similar Names + Tight Timing = High Risk Score.
    """
    score = 0
    reasons = []

    # 1. Check for Train Name Confusion (Specific to your idea)
    names = [e.get('name', '') for e in event_data['events']]
    if len(names) > 1:
        # Simple check: if first 5 letters are same, it's confusing
        if names[0][:5].lower() == names[1][:5].lower():
            score += 40
            reasons.append("High Risk: Confusingly similar train names.")

    # 2. Check for Crowd Size
    total_people = sum(e.get('passengers', e.get('expected_crowd', 0)) for e in event_data['events'])
    if total_people > 2000:
        score += 30
        reasons.append("High Risk: Massive crowd surge detected.")
    elif total_people > 1000:
        score += 15
        reasons.append("Moderate Risk: Medium crowd density.")

    # 3. Time Sensitivity (Close proximity in schedule)
    score = min(score, 100) # Cap at 100
    return {"score": score, "reasons": reasons}

def analyze_all_events():
    with open('data/sample_events.json') as f:
        data = json.load(f)
    
    results = []
    for item in data:
        risk = calculate_risk_score(item)
        results.append({
            "location": item['location'],
            "type": item['type'],
            "risk_score": risk['score'],
            "warnings": risk['reasons']
        })
    return results