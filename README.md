```python
from bom_decompressor import decompress_and_decode
```

## With compressed data
```python
result = decompress_and_decode(compressed_data)
```

## With uncompressed data (with BOM)
```python
result = decompress_and_decode(bom_data)
```