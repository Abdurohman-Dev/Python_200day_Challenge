def process_sample(sample_id, weight_str):
    try:
        weight = float(weight_str)
        if weight <= 0:
            raise ValueError("Weight must be greater than zero!")
    except ValueError as err:
        print(f"[{sample_id}] Failed: {err}")
    else:
        print(f"[{sample_id}] Success: {weight}g recoreded.")
    finally:
        print(f"[{sample_id}] Log closed.\n")
process_sample("GEO-01", "125.5")
process_sample("GEO-02", "-10")
process_sample("GEO-03", "unknown")