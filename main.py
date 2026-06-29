import json
import time

from tqdm import tqdm

from yandex_disk import YandexDisk


def get_cat_url(text):
    return f"https://cataas.com/cat/says/{text}"


def save_result_to_json(file_info):
    with open("result.json", "w", encoding="utf-8") as file:
        json.dump(file_info, file, ensure_ascii=False, indent=4)


def main():
    text = input("Введите текст для картинки: ")
    folder_name = input("Введите название группы Нетологии: ")

    file_name = f"{text}.jpg"
    disk_path = f"{folder_name}/{file_name}"
    cat_url = get_cat_url(text)

    disk = YandexDisk()
    disk.create_folder(folder_name)

    for _ in tqdm(range(1), desc="Загрузка картинки"):
        disk.upload_file_from_url(cat_url, disk_path)
        time.sleep(2)

    file_data = disk.get_file_info(disk_path)

    result = [
        {
            "file_name": file_name,
            "size": file_data.get("size")
        }
    ]

    save_result_to_json(result)

    print("Готово! Файл result.json сохранён.")


if __name__ == "__main__":
    main()
