from azure.storage.blob import BlobServiceClient
from src.config.settings import AZURE_CONNECTION_STRING, AZURE_CONTAINER_NAME
import io
from PIL import Image

class StorageService:
    def __init__(self):
        self.blob_service_client = BlobServiceClient.from_connection_string(AZURE_CONNECTION_STRING)
        self.container_name = AZURE_CONTAINER_NAME

    def upload_image_from_bytes(self, image_data: bytes, blob_name: str) -> str:
        """Upload bytes to Azure Blob and return the blob URL."""
        blob_client = self.blob_service_client.get_blob_client(container=self.container_name, blob=blob_name)
        blob_client.upload_blob(image_data, blob_type="BlockBlob", overwrite=True)
        return blob_client.url

    def upload_pil_image(self, pil_image, blob_name: str) -> str:
        """Upload a PIL Image to Azure Blob and return URL."""
        buffer = io.BytesIO()
        pil_image.save(buffer, format='PNG')
        buffer.seek(0)
        return self.upload_image_from_bytes(buffer.getvalue(), blob_name)