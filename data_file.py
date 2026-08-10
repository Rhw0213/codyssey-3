import json

def load_file(path = "data.json"):
    try:
        with open("data.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"오류: {path} 파일을 찾을수 없습니다.")
        return None
    except json.JSONDecodeError as e:
        print(f"오류: json 형식이 올바르지 않습니다 ({e}).")
        return None