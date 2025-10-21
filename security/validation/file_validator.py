import magic
import os
from typing import List, Tuple

class FileValidator:
    ALLOWED_MIME_TYPES = {
        'application/pdf': ['.pdf'],
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
        'application/msword': ['.doc']
    }
    
    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
    
    def validate_file(self, file_path: str) -> Tuple[bool, str]:
        if not os.path.exists(file_path):
            return False, "File does not exist"
        
        file_size = os.path.getsize(file_path)
        if file_size > self.MAX_FILE_SIZE:
            return False, "File size exceeds limit"
        
        mime_type = magic.from_file(file_path, mime=True)
        if mime_type not in self.ALLOWED_MIME_TYPES:
            return False, "Invalid file type"
        
        file_ext = os.path.splitext(file_path)[1].lower()
        if file_ext not in self.ALLOWED_MIME_TYPES[mime_type]:
            return False, "File extension doesn't match content"
        
        return True, "Valid file"
