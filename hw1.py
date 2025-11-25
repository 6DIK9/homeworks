def merge_user_logs(log1: dict, log2: dict) -> str:
    if not log1 and not log2:
        return None 
    for i in log2:
        name = i
        amount = log2[i]
        log1[name] = log1.get(name,0)+amount
    return max(log1, key=lambda x: log1[x])

print(merge_user_logs({}, {}))
# jami: {"aziz": 6, "laylo": 3, "jasur": 6, "madina": 7}
# Output: "madina"
