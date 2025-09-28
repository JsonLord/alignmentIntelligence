import os
from .secondme_client import SecondMeClient

class TrainingManager:
    """
    Manages the training of models for personas.
    """
    def __init__(self, client=None):
        """
        Initializes the manager with a SecondMeClient instance.
        """
        self.client = client if client else SecondMeClient()

    def train_with_documents(self, persona_id, documents_folder="Codebase/documents", support_model="default", base_model="default"):
        """
        Trains a persona's model using all documents in a specified folder.
        Makes a POST request to /api/personas/{persona_id}/training-documents.
        """
        if not persona_id:
            print("Invalid persona ID.")
            return None

        if not os.path.isdir(documents_folder):
            print(f"Error: Directory not found at {documents_folder}")
            return None

        file_paths = [os.path.join(documents_folder, f) for f in os.listdir(documents_folder) if os.path.isfile(os.path.join(documents_folder, f))]

        if not file_paths:
            print(f"No files found in {documents_folder}")
            return None

        files = []
        for file_path in file_paths:
            try:
                files.append(('files', (os.path.basename(file_path), open(file_path, 'rb'), 'application/octet-stream')))
            except FileNotFoundError:
                print(f"Error: File not found at {file_path}")
                for _, f, _ in files:
                    f.close()
                return None

        endpoint = f"/api/personas/{persona_id}/train"
        training_data = {
            'support_model': support_model,
            'base_model': base_model
        }
        response = self.client.post(endpoint, data=training_data, files=files)

        for _, f, _ in files:
            f.close()

        return response
