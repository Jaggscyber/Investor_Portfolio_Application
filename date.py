from datetime import datetime

def convert(date_str):
    return datetime.strptime(date_str.replace('-', '/'), "%d/%m/%Y").strftime("%Y-%m-%d")

