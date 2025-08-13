class ResponseDto:
    def success(self,key, value):
        return {
            "key": key,
            "value": value
        }
