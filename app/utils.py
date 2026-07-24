import hashlib

from config import HASH_CHUNK_SIZE

def calculate_pdf_hash(pdf_path: str) -> str:
    """
    PDF 파일의 SHA-256 Hash를 생성하여 반환한다.

    Args:
        pdf_path (str): PDF 파일 경로

    Returns:
        str: SHA-256 Hash 문자열
    """

    sha256 = hashlib.sha256()

    with open(pdf_path, "rb") as pdf_file:

        while True:
            chunk = pdf_file.read(HASH_CHUNK_SIZE)

            if not chunk:
                break

            sha256.update(chunk)

    return sha256.hexdigest()