import os
import re

from fastapi import UploadFile

from .BaseController import BaseController
from .ProjectController import ProjectController
from models import ResponseSignal

class DataController(BaseController):

    def __init__(self):
        super().__init__()
        self.size_scale = 1048576

    def validate_uploaded_file(self, file: UploadFile):
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False, ResponseSignal.FILE_TYPE_NOT_SUPPORTED.value
        if  file.size is None or file.size > self.app_settings.FILE_MAX_SIZE * self.size_scale:
            return False, ResponseSignal.FILE_SIZE_EXCEEDED.value
        
        return True, ResponseSignal.FILE_VALIDATION_SUCCESS.value

    def generate_unique_filepath(self, orig_file_name: str, project_id: str):
        random_key = self.generate_random_string()
        project_dir = ProjectController().get_project_path(project_id=project_id)

        clean_file_name = self.get_clean_file_name(orig_file_name=orig_file_name)

        new_file_path = os.path.join(project_dir, random_key + "_" + clean_file_name)

        while os.path.exists(new_file_path):
            random_key = self.generate_random_string()
            new_file_path = os.path.join(project_dir, random_key + "_" + clean_file_name)

        return new_file_path, random_key + "_" + clean_file_name

    def get_clean_file_name(self, orig_file_name: str):

        # replace spaces with underscore
        cleaned_file_name = orig_file_name.replace(" ", "_")
        
        # remove any special characters, except underscore and .
        cleaned_file_name = re.sub(r'[^\w.]', '', cleaned_file_name.strip())
        return cleaned_file_name
