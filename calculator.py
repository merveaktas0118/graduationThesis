def calculate_tl(gold_type, amount, gram_price):
    if gold_type == "24":
        return amount * gram_price
    elif gold_type == "22":
        return amount * gram_price * 0.916
    return 0
