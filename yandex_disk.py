import requests

from config import YANDEX_API_URL, YANDEX_TOKEN


class YandexDisk:
    def __init__(self):
        self.headers = {
            "Authorization": f"OAuth {YANDEX_TOKEN}"
        }

    def create_folder(self, folder_name):
        response = requests.put(
            YANDEX_API_URL,
            headers=self.headers,
            params={"path": folder_name}
        )

        if response.status_code == 201:
            print(f"Папка {folder_name} создана")
        elif response.status_code == 409:
            print(f"Папка {folder_name} уже существует")
        else:
            response.raise_for_status()

    def upload_file_from_url(self, file_url, disk_path):
        response = requests.post(
            f"{YANDEX_API_URL}/upload",
            headers=self.headers,
            params={
                "path": disk_path,
                "url": file_url,
                "overwrite": "true"
            }
        )

        response.raise_for_status()
        print(f"Файл {disk_path} отправлен на загрузку")

    def get_file_info(self, disk_path):
        response = requests.get(
            YANDEX_API_URL,
            headers=self.headers,
            params={"path": disk_path}
        )

        response.raise_for_status()
        return response.json()
