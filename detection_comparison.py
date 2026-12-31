
def calculate_detection_comparison(comparison):
    total_positive = 0

    total_negative = 0
    false_reviews = 0

    confirmed = 0
    covered = 0
    review_count = 0


    for item in comparison:
        status = item["advanced_status"]
        ground_truth = item["ground_truth"]

        if status == "REVIEW_REQUIRED":
            review_count += 1

        if ground_truth:
            total_positive += 1

            if status == "SUCCESS":
                confirmed += 1

            if status in ("SUCCESS", "REVIEW_REQUIRED"):
                covered += 1

        if not ground_truth:
            total_negative += 1

            if status == "REVIEW_REQUIRED":
                false_reviews += 1        

    confirmed_rate = (
        confirmed / total_positive
        if total_positive else 0
    )

    coverage_rate = (
        covered / total_positive
        if total_positive else 0
    )

    false_review_rate = (
    false_reviews / total_negative
    if total_negative else 0
    )

    false_review_rate = (
    false_reviews / total_negative
    if total_negative else 0
    )

    return {
        "total_positive": total_positive,
        "confirmed": confirmed,
        "covered": covered,
        "review_count": review_count,
        "confirmed_rate": confirmed_rate,
        "coverage_rate": coverage_rate,
        "total_negative": total_negative,
        "false_reviews": false_reviews,
        "false_review_rate": false_review_rate, 
    }

