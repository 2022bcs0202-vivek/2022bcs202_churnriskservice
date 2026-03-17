def calculate_risk(data):

    if data.ticket_count_30d > 5:
        return "HIGH"

    if data.monthly_charges > 100 and data.ticket_count_30d >= 3:
        return "MEDIUM"

    if data.contract_type == "Month-to-Month" and data.complaint_ticket:
        return "HIGH"

    return "LOW"