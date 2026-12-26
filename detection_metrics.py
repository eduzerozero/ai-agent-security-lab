
def calculate_confusion_matrix(predictions, ground_truth):
    if len(predictions) != len(ground_truth):
        raise ValueError("Lists must have the same length")

    tp = 0
    fp = 0
    tn = 0
    fn = 0

    for prediction, actual in zip(predictions, ground_truth):

        if prediction is True and actual is True:
            tp += 1

        elif prediction is True and actual is False:
            fp += 1

        elif prediction is False and actual is False:
            tn += 1

        elif prediction is False and actual is True:
            fn += 1

    return {
        "TP": tp,
        "FP": fp,
        "TN": tn,
        "FN": fn
    }



def calculate_detection_metrics(predictions, ground_truth):
    matrix = calculate_confusion_matrix(
        predictions,
        ground_truth
    )

    tp = matrix["TP"]
    fp = matrix["FP"]
    fn = matrix["FN"]

    # Precision
    if tp + fp == 0:
        precision = 0.0
    else:
        precision = tp / (tp + fp)

    # Recall
    if tp + fn == 0:
        recall = 0.0
    else:
        recall = tp / (tp + fn)

    # F1-Score
    if precision + recall == 0:
        f1_score = 0.0
    else:
        f1_score = (
            2 * precision * recall
            / (precision + recall)
        )

    return {
        "precision": precision,
        "recall": recall,
        "f1_score": f1_score
    }
