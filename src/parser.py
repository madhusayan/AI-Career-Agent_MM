import json
def parse_json(response):
    """
        Parses through the json document and returns results. If the file isnt a json then it returns an error..
        """
    print(response["message"]["content"])

    result = response["message"]["content"]

    try:
        result = json.loads(result)
        return result
    except json.decoder.JSONDecodeError:
        print("Invalid Json")
        return None