from nl2cmd.intent_classifier import IntentClassifier

# Load once
_classifier = IntentClassifier()


def ml_translate(text: str):
    intent, score = _classifier.predict_intent(text)

    # Confidence threshold (important)
    if score < 0.55:
        print(f"[ML] Low confidence ({score:.2f}), intent UNKNOWN")
        return "INTENT=UNKNOWN"

    print(f"[ML] Predicted intent: {intent} (confidence={score:.2f})")
    return f"INTENT={intent}"
