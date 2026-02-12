import sys 
from src.project.logger import logger




class CustomException(Exception):
    def __init__(self, message, error_detail: sys):
        super().__init__(message)
        self.error_message = self.get_detailed_error_message(message, error_detail)

    @staticmethod
    def get_detailed_error_message(message, error_detail: sys):
        _, _, exc_tb = error_detail.exc_info()
        file_name = exc_tb.tb_frame.f_code.co_filename
        line_number = exc_tb.tb_lineno
        detailed_message = f"Error occurred in file: {file_name} at line: {line_number} with message: {message}"
        return detailed_message

    def __str__(self):
        return self.error_message