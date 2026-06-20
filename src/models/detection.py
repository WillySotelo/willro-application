class Detection:
    def __init__(self, id: int, user_id: int, date: str, time: str,
                 threat: str, url_capture: str, url_result: str,
                 rec1: str, rec2: str, rec3: str):
        self.id = id
        self.user_id = user_id
        self.date = date
        self.time = time
        self.threat = threat
        self.url_capture = url_capture
        self.url_result = url_result
        self.rec1 = rec1
        self.rec2 = rec2
        self.rec3 = rec3