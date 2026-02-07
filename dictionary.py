student_data = {"id1": {"Name":"John","Grade":"8","Subject":["Math","Science"]},
                "id2": {"Name":"Jane","Grade":"9","Subject":["English","History"]},
                "id3": {"Name":"Sohan","Grade":"8","Subject":["Math","Science"]},
                "id4": {"Name":"Sara","Grade":"9","Subject":["English","History"]}}
result = {}
for key, value in student_data.items():
    if value not in result.values():
        result[key] = value
print(result)