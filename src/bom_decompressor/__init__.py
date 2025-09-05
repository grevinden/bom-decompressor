import zlib

__all__ = ['decompress_and_decode']


def decompress_and_decode(data: bytes) -> str:
    """
    Декомпрессия и декодирование данных с обработкой BOM.

    Если данные не начинаются с BOM UTF-8, выполняется декомпрессия zlib
    перед декодированием. Использует режим raw decompression (-15).

    Args:
        data: Входные байты (возможно сжатые)

    Returns:
        Декодированная строка UTF-8

    Raises:
        zlib.error: Если данные не могут быть декомпрессированы
        UnicodeDecodeError: Если данные не могут быть декодированы
    """
    if not data.startswith(b'\xef\xbb\xbf'):
        data = zlib.decompress(data, wbits=-15)
    return data.decode('utf-8-sig')
