def result_summary(logs):
    summary = {}
    
    for status in logs:
        if status in summary:
            summary[status] = summary[status] + 1
        else:
            summary[status] = 1
            
    return summary

# Test it!
results = ["pass", "fail", "pass", "pass", "fail"]
print(result_summary(results))
