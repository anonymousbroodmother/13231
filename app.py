
import os
from collections import defaultdict
from pathlib import Path

def analyze_directory(path: str) -> dict:
    if not os.path.isdir(path):
        raise ValueError("Указанный путь не является директорией.")

    file_count = 0
    total_size = 0
    files_list = []
    extension_stats = defaultdict(int)

    for root, _, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)
            try:
                size = os.path.getsize(file_path)
                file_count += 1
                total_size += size
                files_list.append((file_path, size))


                _, ext = os.path.splitext(file)
                ext = ext.lower() if ext else "[no_ext]"
                extension_stats[ext] += 1
            except (OSError, IOError):
                continue

    return {
        "file_count": file_count,
        "total_size": total_size,
        "files_list": files_list,
        "extension_stats": dict(extension_stats)
    }

def format_bytes(bytes_val: int) -> str:
    """Преобразует байты в человекочитаемый формат."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes_val < 1024.0:
            return f"{bytes_val:.2f} {unit}"
        bytes_val /= 1024.0
    return f"{bytes_val:.2f} TB"

def save_report(data: dict, output_path: str = "report.txt"):
    """Сохраняет отчёт в файл report.txt."""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("=== АНАЛИЗ ФАЙЛОВОЙ СИСТЕМЫ ===\n\n")
        f.write(f"Общее количество файлов: {data['file_count']}\n")
        f.write(f"Общий размер: {data['total_size']} байт ({format_bytes(data['total_size'])})\n\n")

        f.write("Список файлов:\n")
        for path, size in sorted(data['files_list'], key=lambda x: x[1], reverse=True):
            f.write(f"{path} — {format_bytes(size)}\n")

        f.write("\nСтатистика по расширениям:\n")
        for ext, count in sorted(data['extension_stats'].items(), key=lambda x: x[1], reverse=True):
            f.write(f"{ext}: {count} файл(ов)\n")

    print(f"Отчёт сохранён в: {os.path.abspath(output_path)}")

def main():
    print("Анализатор файловой системы (кроссплатформенный)")
    print("Введите путь к директории (например: . или /home/user/docs):")
    user_path = input("> ").strip()

    if not user_path:
        print("Путь не указан. Используется текущая директория.")
        user_path = "."

    try:
        data = analyze_directory(user_path)
        save_report(data)
    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()